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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=catalog())
    parser.add_argument("version")
    parser.add_argument("jar", type=Path)
    args = parser.parse_args()
    print("Verified Forge SHA-256", inspect(args.jar.read_bytes(), catalog()[args.profile], args.version))
