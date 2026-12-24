"""Exercise the store boundary offline. Package and log checks also run on real installed artifacts."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import forge
import publish


class ForgePublishingTest(unittest.TestCase):
    def setUp(self):
        self.config = publish.properties("gradle.properties")
        self.label, group = next(iter(forge.catalog().items()))
        self.pid = "forge-" + self.label
        self.groups = {self.label: dict(group, release=True)}
        self.enterContext(patch("forge.catalog", return_value=self.groups))
        self.selection = publish.profiles(self.config, self.pid)
        self.p = self.selection[self.pid]
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.folder = self.root / ("validated-" + self.pid)
        self.jar = self.folder / "release" / self.pid / (
            f"bigger-boats-forge-mc{self.label}-{self.config['mod_version']}.jar")
        self.jar.parent.mkdir(parents=True)
        self.jar.write_bytes(b"only Forge bytes")
        self.output = self.folder / "modrinth/upload-plan.json"
        self.output.parent.mkdir()
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def test_enabled_only_and_distinct(self):
        self.assertEqual(publish.profiles(self.config, "")[self.pid], self.p)
        self.assertEqual(self.p["loader"], "forge")
        self.assertEqual(self.p["modrinth_game_versions"].split(","), list(self.p["runtimes"]))
        for invalid in (self.label, self.pid + "," + self.pid, "forge-1.21.2"):
            with self.assertRaises(ValueError):
                publish.profiles(self.config, invalid)
        self.groups[self.label]["release"] = False
        self.assertNotIn(self.pid, publish.profiles(self.config, ""))
        with self.assertRaises(ValueError):
            publish.profiles(self.config, self.pid)

    def validate(self):
        return publish.validated(self.config, self.selection, self.root, "release", "listed")

    def plan(self):
        plan, _ = publish.native_plan(self.config, self.p, self.folder, "release", "listed")
        self.output.write_text(json.dumps([plan]))
        return plan

    def test_bad_jar_or_missing_evidence(self):
        self.jar.write_bytes(b"PK-not-a-mod")
        with self.assertRaises(zipfile.BadZipFile):
            self.plan()
        with patch("forge.inspect", return_value="digest"), self.assertRaises(FileNotFoundError):
            self.plan()

    @patch.dict(os.environ, {"GITHUB_SHA": "current"}, clear=True)
    @patch("forge.inspect", return_value="digest")
    @patch("forge.verify_logs")
    def test_recheck_plans_and_recovery_commit(self, verify, inspect):
        plan = self.plan()
        inspect.assert_called_once_with(self.jar.read_bytes(), self.p, self.config["mod_version"])
        verify.assert_called_once_with(self.label, self.p, self.folder / "smoke-logs" / self.pid,
                                       "digest", commit="current")
        with patch.dict(os.environ, MODRINTH_RUN_ID="12", SOURCE_SHA="original"):
            self.validate()
            self.assertEqual(verify.call_args.kwargs["commit"], "original")
        for edit in ({"sha512": "bad"}, {"file": "other.jar"}, {"profile_id": "other"},
                     *({"metadata": dict(plan["metadata"], **change)} for change in (
                         {"loaders": ["neoforge"]}, {"game_versions": ["1.20.5"]},
                         {"dependencies": ["fabric-api"]}, {"project_id": "wrong"}, {"changelog": ""}))):
            self.output.write_text(json.dumps([plan | edit]))
            with self.assertRaisesRegex(ValueError, "upload plan"):
                self.validate()

    @patch.dict(os.environ, {"MODRINTH_TOKEN": "mock", "CURSEFORGE_TOKEN": "mock"}, clear=True)
    @patch("forge.inspect", return_value="digest")
    @patch("forge.verify_logs")
    @patch("publish.request")
    def test_dry_run_and_both_posts(self, request, verify, inspect):
        plan = self.plan()
        jars = self.validate()
        data = plan["metadata"]
        self.assertEqual(data["loaders"], ["forge"])
        self.assertEqual(data["game_versions"], list(self.p["runtimes"]))
        self.assertEqual(data["dependencies"], [])
        self.assertEqual(data["project_id"], "AqXkZezn")
        self.assertEqual(data["version_number"], self.config["mod_version"] + "+forge-mc" + self.label)
        self.assertEqual(data["changelog"], publish.release_notes(self.config, "forge"))
        games = data["game_versions"]
        catalog = [dict(name=name, id=i, gameVersionTypeID=5)
                   for i, name in enumerate([*games, "Forge", "Client", "Server"], 1)]
        for bad in (catalog + [catalog[-3]], [*catalog[:-3], *catalog[-2:]]):
            with self.assertRaisesRegex(ValueError, "Forge"):
                publish.curseforge_ids(bad, games, ["forge"])
        ids = publish.curseforge_ids(catalog, games, ["forge"])
        args = (self.config, jars, ["modrinth", "curseforge"], ids)
        with contextlib.chdir(self.root):
            publish.deliver(*args, False)
            request.assert_not_called()
            request.side_effect = [[], {"id": "test"}, {"id": 12}]
            publish.deliver(*args, True)
        self.assertEqual(request.call_count, 3)
        output = self.root / "release-report"
        for post, store in zip(request.call_args_list[1:], ("modrinth", "curseforge")):
            self.assertEqual(post.args[0], store)
            self.assertIn(self.jar.read_bytes(), post.args[3])
            report = json.loads((output / f"{store}-{self.pid}.json").read_bytes())
            self.assertEqual(report["file"], self.jar.name)
            self.assertEqual(report["sha512"], hashlib.sha512(self.jar.read_bytes()).hexdigest())
        self.assertEqual(report["path"], "/api/projects/1866973/upload-file")
        self.assertEqual(report["metadata"]["displayName"],
                         f"Bigger Boats {self.config['mod_version']} (Forge {self.label})")
        self.assertNotIn("relations", report["metadata"])
        self.assertEqual(report["metadata"]["gameVersions"], list(ids.values()))
        self.assertEqual(len((output / "uploaded.txt").read_text().splitlines()), 2)
