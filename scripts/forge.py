"""Validate Bigger Boats' Forge profiles, packages and installed launch evidence."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import tomllib
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/forge"
PACKAGE = "tempeststudios/biggerboats/"
ICON = "assets/bigger-boats/icon.jpg"
MIXINS = "bigger-boats.mixins.json"
CAPACITY = "bigger-boats.capacity.mixins.json"
REFMAP = "bigger-boats.refmap.json"


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate key in Forge manifest")
    return result


def catalog():
    groups = json.loads((MODULE / "profiles.json").read_bytes(), object_pairs_hook=unique)
    seen = set()
    for label, p in groups.items():
        pins = p["runtimes"]
        games = list(pins)
        if (not games or p["anchor"] not in pins or seen.intersection(games)
                or type(p["release"]) is not bool or p["java"] not in (17, 21)
                or p["compat"] not in ("1.20-1.21.1", "renderState")
                or any(not re.fullmatch(r"\d+\.\d+(?:\.\d+)?", game) for game in games)
                or label != (games[0] if len(pins) == 1 else games[0] + "-" + games[-1])
                or games != sorted(games, key=lambda s: list(map(int, s.split("."))))
                or any(not re.fullmatch(r"\d+\.\d+\.\d+", value) for value in pins.values())):
            raise ValueError(f"Invalid Forge profile {label}")
        seen.update(games)
    return groups


def version_rows(games, coordinates, labels, groups):
    pins = {game: pin for group in groups.values() for game, pin in group["runtimes"].items()}
    stable = {v["id"] for v in games if v["type"] == "release" and re.fullmatch(r"\d+\.\d+(?:\.\d+)?", v["id"])}

    def numbers(version):
        return tuple(map(int, version.split(".")))

    for game in pins:
        if game not in stable or game not in labels or f"{game}-{pins[game]}" not in coordinates:
            raise ValueError(f"Missing stable game, Modrinth label or Forge build for {game}")
    for game in sorted(stable, key=numbers):
        if numbers(game) >= (1, 20):
            matching = [v.removeprefix(game + "-") for v in coordinates if v.startswith(game + "-")]
            releases = [v for v in matching if re.fullmatch(r"\d+\.\d+\.\d+", v)]
            latest = max(releases, key=numbers) if releases else ("nonstandard" if matching else "-")
            yield game, pins.get(game, "-"), latest, "yes" if game in labels else "-"


def show_versions():
    """Read-only discovery. Installer checksums and game metadata are checked during preparation."""
    import sys
    from xml.etree import ElementTree
    sys.path.insert(0, str(ROOT / "modules/neoforge"))
    from prepare import download

    manifest = json.loads(download("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"))
    maven = ElementTree.fromstring(download("https://maven.minecraftforge.net/net/minecraftforge/forge/maven-metadata.xml"))
    coordinates = {v.text for v in maven.findall("./versioning/versions/version")}
    tags = "https://api.modrinth.com/v2/tag/"
    labels = {v["version"] for v in json.loads(download(tags + "game_version")) if v["version_type"] == "release"}
    if not any(v["name"] == "forge" and "mod" in v["supported_project_types"]
               for v in json.loads(download(tags + "loader"))):
        raise ValueError("Missing Forge loader on Modrinth")
    print("Minecraft   Pinned      Newest      Modrinth")
    for game, pin, latest, present in version_rows(manifest["versions"], coordinates, labels, catalog()):
        print(f"{game:11} {pin:11} {latest:11} {present}")


def inspect(blob, profile, version):
    state = profile["compat"] == "renderState"
    pins = profile["runtimes"]
    floors = {}
    for pin in pins.values():
        floors.setdefault(int(pin.split(".")[0]), pin)
    srg = min(floors) < 50
    configs = [MIXINS, CAPACITY] if state else [MIXINS]
    classes = ["BiggerBoats", "BiggerBoatsConfig", "BiggerBoatsGeometry", "BiggerBoatsForge",
               "mixin/BoatCapacityMixin", "mixin/BiggerBoatsRendererMixin"]
    if state:
        classes.extend(["BoatTargets", "mixin/ServerConfigMixin"])
    resources = ["LICENSE", "LICENSE-GPL-3.0", ICON, "META-INF/MANIFEST.MF",
                 "META-INF/mods.toml", "pack.mcmeta", *configs]
    if srg:
        resources.append(REFMAP)
    with zipfile.ZipFile(io.BytesIO(blob)) as jar:
        files = [n for n in jar.namelist() if not n.endswith("/")]
        expected = set(resources) | {PACKAGE + name + ".class" for name in classes}
        if len(files) != len(expected) or set(files) != expected or jar.testzip():
            raise ValueError(f"Missing, duplicate or unexpected Forge entries: {set(files) ^ expected}")
        for path in ("LICENSE", "LICENSE-GPL-3.0", ICON):
            source = ROOT / ("src/main/resources" if path == ICON else "") / path
            if jar.read(path) != source.read_bytes():
                raise ValueError(f"Unexpected contents in {path}")
        for name in classes:
            data = jar.read(PACKAGE + name + ".class")
            if (int.from_bytes(data[6:8], "big") != 44 + profile["java"]
                    or b"net/neoforged/" in data or b"net/fabricmc/" in data
                    or (name == "BiggerBoatsForge" and (b"net/minecraftforge/fml/common/Mod;" not in data
                                                       or b"net/minecraft/client/" in data))):
                raise ValueError(f"Invalid Forge class {name}")
        meta = tomllib.loads(jar.read("META-INF/mods.toml").decode())
        [info] = meta["mods"]
        deps = meta["dependencies"]
        expected_deps = {"forge": ",".join(f"[{pin},{major+1})" for major, pin in floors.items()),
                         "minecraft": ",".join(f"[{game}]" for game in pins)}
        if (meta["modLoader"] != "javafml" or meta["loaderVersion"] != f"[{min(floors)},)"
                or meta.get("clientSideOnly") or meta["license"] != "LGPL-3.0-or-later"
                or info["modId"] != "biggerboats" or info["displayName"] != "Bigger Boats"
                or info["version"] != version or info["logoFile"] != ICON
                or info["displayTest"] != "IGNORE_ALL_VERSION" or set(deps) != {"biggerboats"}
                or len(deps["biggerboats"]) != 2 or any(d["side"] != "BOTH" or d["mandatory"] is not True
                                                       for d in deps["biggerboats"])
                or {d["modId"]: d["versionRange"] for d in deps["biggerboats"]} != expected_deps):
            raise ValueError("Incorrect Forge metadata")
        manifest = jar.read("META-INF/MANIFEST.MF").decode().replace("\r\n ", "")
        if "MixinConfigs: " + ",".join(configs) not in manifest.splitlines():
            raise ValueError("Incorrect Forge mixin manifest")
        for config in configs:
            mix = json.loads(jar.read(config))
            capacity = config == CAPACITY
            common = "ServerConfigMixin" if state and not capacity else "BoatCapacityMixin"
            if (mix["package"] != "tempeststudios.biggerboats.mixin" or mix["required"] is not True
                    or mix["compatibilityLevel"] != f"JAVA_{profile['java']}"
                    or mix["mixins"] != [common] or mix.get("server")
                    or mix.get("client", []) != ([] if capacity else ["BiggerBoatsRendererMixin"])
                    or mix.get("plugin") != ("tempeststudios.biggerboats.BoatTargets" if capacity else None)
                    or mix.get("refmap") != (REFMAP if srg else None) or mix["injectors"]["defaultRequire"] != 1):
                raise ValueError(f"Incorrect Forge injection targets in {config}")
        if srg:
            mappings = json.loads(jar.read(REFMAP))["data"]["searge"]
            for name in ("BoatCapacityMixin", "BiggerBoatsRendererMixin"):
                targets = mappings[PACKAGE + "mixin/" + name]
                if len(targets) != 2 or any(";m_" not in signature for signature in targets.values()):
                    raise ValueError("Incomplete SRG refmap")
        low, high = profile["pack"]
        expected_pack = dict(pack_format=low, supported_formats=[low, high], description="Bigger Boats")
        if high >= 82:
            expected_pack.update(min_format=[low, 0], max_format=[high, 0])
        if json.loads(jar.read("pack.mcmeta"))["pack"] != expected_pack:
            raise ValueError("Incorrect Forge resource pack formats")
    return hashlib.sha256(blob).hexdigest()


def select(request):
    groups = catalog()
    selected = list(groups) if request == "all" else request.split(",")
    if not selected or set(selected) - groups.keys() or len(set(selected)) != len(selected):
        raise ValueError(f"Select distinct Forge ranges from {list(groups)}")
    return selected


def verify_logs(label, profile, directory, digest, *, commit=None):
    report = json.loads((directory / "report.json").read_bytes(), object_pairs_hook=unique)
    checks = [dict(minecraft=game, forge=pin, side=side, passed=True)
              for game, pin in profile["runtimes"].items() for side in ("server", "client")]
    if (report["profile"] != label or report["checks"] != checks or report["sha256"] != digest
            or not re.fullmatch(r"[a-f0-9]{64}", report["probe_sha256"])
            or (commit and report["commit"] != commit)):
        raise ValueError(f"Stale or incomplete Forge report for {label}")
    renderer = "AbstractBoatRenderer" if profile["compat"] == "renderState" else "BoatRenderer"
    for row in checks:
        game, pin, side = row["minecraft"], row["forge"], row["side"]
        raw = (directory / f"{game}-{side}.log").read_bytes()
        if report["logs"][f"{game}-{side}"] != hashlib.sha256(raw).hexdigest():
            raise ValueError(f"Changed Forge log for {game} {side}")
        text = raw.decode(errors="replace")
        markers = [f"BIGGERBOATS_FORGE_RUNTIME game={game} forge={pin}\n"]
        if side == "client":
            markers.append(f"BIGGERBOATS_FORGE_CLIENT_PASS renderer={renderer} geometryThrough=8")
        else:
            markers.extend(["Bigger Boats server started with maxPassengers=6.",
                            "BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS riders=6 overflowRejected=true "
                            "seatsSeparated=true driverVerified=true remount=true",
                            "BIGGERBOATS_FORGE_SERVER_PASS", "Stopping server"])
        if (not all(m in text.replace("\r\n", "\n") for m in markers)
                or any(f in text for f in ("Mixin apply failed", "InjectionError", "InvalidMixinException",
                                           "Missing metadata in pack mod:biggerboats", "Couldn't load mod:biggerboats",
                                           "NoSuchMethodError", "NoClassDefFoundError", "ModLoadingException"))):
            raise ValueError(f"Forge log failed for {game} {side}")
    return report


def verify_group(label, root, release=False, commit=None):
    p = catalog()[label]
    if release and not p["release"]:
        raise ValueError("Cannot verify an unpromoted Forge group as a release")
    key = "forge-" + label
    build = root / "build"
    folder = build / "release" / key if release else root / "modules/forge/build" / label / "candidates"
    version = next(s.split("=")[1] for s in (ROOT / "gradle.properties").read_text().splitlines()
                   if s.startswith("mod_version=")) + ("" if release else "-candidate")
    [jar] = folder.glob("*.jar")
    if jar.name != f"bigger-boats-forge-mc{label}-{version}.jar":
        raise ValueError(f"Wrong Forge package {jar}")
    digest = inspect(jar.read_bytes(), p, version)
    logs = build / ("smoke-logs" if release else "candidate-logs") / key
    report = verify_logs(label, p, logs, digest, commit=commit)
    print("Verified", key, len(report["checks"]), "launches", digest)
    return report


if __name__ == "__main__":
    import os
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=catalog(), nargs="?")
    parser.add_argument("version", nargs="?")
    parser.add_argument("jar", type=Path, nargs="?")
    parser.add_argument("--select")
    parser.add_argument("--versions", action="store_true", help="Compare stable games, Forge builds and Modrinth tags")
    parser.add_argument("--logs", action="store_true")
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    if args.versions:
        show_versions()
    elif args.select is not None:
        print("ranges=" + json.dumps(select(args.select)))
    elif args.logs and args.profile:
        verify_group(args.profile, ROOT, args.release, os.getenv("GITHUB_SHA"))
    elif args.jar and args.version and args.profile:
        print("Verified Forge SHA-256", inspect(args.jar.read_bytes(), catalog()[args.profile], args.version))
    else:
        parser.error("Choose a group and provide a version and jar or --logs")
