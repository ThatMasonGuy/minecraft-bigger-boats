"""Guard coverage and installed evidence independently of downloaded game files."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import forge
import publish


class ForgeTest(unittest.TestCase):
    def test_exact_stable_coverage(self):
        fabric = publish.profiles(publish.properties("gradle.properties"), "")
        games = {game for p in fabric.values() if p["loader"] == "fabric"
                 for game in p["modrinth_game_versions"].split(",")}
        checked = [g for p in forge.catalog().values() for g in p["runtimes"]]
        self.assertCountEqual(checked, games - {"1.20.5", "1.21.2"})

    def test_discovery_distinguishes_pins_gaps_and_new_releases(self):
        games = [{"id": game, "type": "release"} for game in ("1.19", "1.20", "1.20.1", "1.21", "1.21.1")]
        games.append({"id": "26.5", "type": "snapshot"})
        groups = {"1.20.1": {"runtimes": {"1.20.1": "47.4.9"}}}
        coordinates = {"1.20.1-47.4.9", "1.20.1-47.4.32", "1.21.1-52.1.22", "1.21-pre-1"}
        rows = list(forge.version_rows(games, coordinates, {"1.20.1"}, groups))
        self.assertEqual(rows, [("1.20", "-", "-", "-"), ("1.20.1", "47.4.9", "47.4.32", "yes"),
                                ("1.21", "-", "nonstandard", "-"), ("1.21.1", "-", "52.1.22", "-")])
        for coords, tags in ((coordinates, set()), (set(), {"1.20.1"})):
            with self.assertRaises(ValueError):
                list(forge.version_rows(games, coords, tags, groups))

    def test_release_selection(self):
        profiles = publish.profiles(publish.properties("gradle.properties"), "")
        ids = [p["profile_id"] for p in profiles.values()]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual([key for key, p in profiles.items() if p["loader"] == "forge"],
                         ["forge-1.20-1.20.4", "forge-1.20.6-1.21.1", "forge-1.21.3-26.4.1"])
        self.assertEqual(len(profiles), 9)

    def test_selection(self):
        self.assertEqual(forge.select("all"), list(forge.catalog()))
        for request in ("", "all,all", "unknown", "1.20-1.20.4,1.20-1.20.4", "1.21.2", "neoforge-1.20.2-1.21.1"):
            with self.assertRaises(ValueError):
                forge.select(request)
        with self.assertRaises(ValueError):
            json.loads('{"game":"1","game":"2"}', object_pairs_hook=forge.unique)

    def test_both_sides_and_identity(self):
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        label = "1.21.1"
        p = {"runtimes": {label: "52.1.22"}, "compat": "1.20-1.21.1"}
        report = dict(profile=label, checks=[], sha256="1"*64, probe_sha256="0"*64, logs={}, commit="HEAD")
        for side, result in [
            ("server", "Bigger Boats server started with maxPassengers=6.\n"
             "BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS riders=6 overflowRejected=true seatsSeparated=true "
             "driverVerified=true remount=true\nBIGGERBOATS_FORGE_SERVER_PASS\nStopping server"),
            ("client", "BIGGERBOATS_FORGE_CLIENT_PASS renderer=BoatRenderer geometryThrough=8")]:
            data = ("BIGGERBOATS_FORGE_RUNTIME game=1.21.1 forge=52.1.22\n" + result).encode()
            (root / f"{label}-{side}.log").write_bytes(data)
            report["logs"][f"{label}-{side}"] = hashlib.sha256(data).hexdigest()
            report["checks"].append(dict(minecraft=label, forge="52.1.22", side=side, passed=True))

        def verify(**changes):
            (root / "report.json").write_text(json.dumps(report | changes))
            forge.verify_logs(label, p, root, "1"*64, commit="HEAD")

        verify()
        for bad in (dict(commit="old"), dict(checks=report["checks"][:1]), dict(sha256="2"*64)):
            with self.assertRaises(ValueError):
                verify(**bad)
        log = root / "1.21.1-server.log"
        log.write_bytes(log.read_bytes().replace(b"riders=6", b"riders=4"))
        with self.assertRaisesRegex(ValueError, "Changed"):
            verify()
        report["logs"]["1.21.1-server"] = hashlib.sha256(log.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError, "log failed"):
            verify()
