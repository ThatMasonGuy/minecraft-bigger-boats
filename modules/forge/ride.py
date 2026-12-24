"""Loopback Minecraft 1.21.1 rides with seven vanilla clients, then six and one enhanced client."""
import argparse
import json
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "neoforge"))
import installed
from vanilla_ride_test import HOST, client, test_id, vanilla_classpath, wait_for

GAME = "1.21.1"
LABEL, = [k for k, p in installed.FORGE_PROFILES.items() if p["anchor"] == GAME]
PIN = installed.FORGE_PROFILES[LABEL]["runtimes"][GAME]
INSTALL = installed.FORGE_WORK / "installed" / GAME
OUTPUT = installed.FORGE / "build" / LABEL
JAVA = installed.java_for(GAME)


def launch(folder, args, *flags):
    with (folder / "console.log").open("wb") as out:
        return subprocess.Popen(installed.command(GAME, folder, args, *flags), cwd=folder,
                                env=installed.isolated_env(folder), stdin=subprocess.PIPE,
                                stdout=out, stderr=subprocess.STDOUT)


def close(children):
    for child in children:
        if child.poll() is None:
            child.terminate()
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()


def enhanced_client(folder, port, jars):
    mods = folder / "mods"
    mods.mkdir(parents=True)
    for jar in jars:
        shutil.copyfile(jar, mods / jar.name)
    args = installed.client_args(folder, INSTALL, GAME, PIN, True)
    args[args.index("--username") + 1] = folder.name
    args[args.index("--uuid") + 1] = test_id(folder.name).hex
    args += ["--quickPlayMultiplayer", f"{HOST}:{port}"]
    with (folder / "options.txt").open("a") as out:
        out.write("cameraType:1\nskipMultiplayerWarning:true\njoinedFirstServer:true\ntutorialStep:none\n")
    return launch(folder, args, "-Dbiggerboats.enhanced=true")


def run(eula, release, config_only):
    base = Path(tempfile.mkdtemp(dir=installed.FORGE_WORK, prefix="ride-"))
    print(base, flush=True)
    server = base / "server"
    mods = server / "mods"
    mods.mkdir(parents=True)
    args = installed.server_args(server, INSTALL, PIN, eula, GAME)
    props = server / "server.properties"
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        port = sock.getsockname()[1]
    props.write_text(props.read_text().replace("server-port=0", f"server-port={port}")
                     + "max-players=7\nwhite-list=true\nspawn-animals=false\n")
    names = [f"BoatTest{i}" for i in range(1, 8)]
    (server / "whitelist.json").write_text(json.dumps([dict(name=n, uuid=str(test_id(n))) for n in names]))
    directory = installed.ROOT / "build/release" / ("forge-" + LABEL) if release else OUTPUT / "candidates"
    [jar] = directory.glob("*.jar")
    if jar.name.endswith("-candidate.jar") == release or not jar.name.startswith(f"bigger-boats-forge-mc{LABEL}-"):
        raise ValueError("Wrong ride jar")
    paths = [jar, OUTPUT / "probes/bigger-boats-ride-test.jar"]
    hashes = {p.name: installed.sha(p) for p in paths}
    (base / "sha256.json").write_text(json.dumps(hashes, indent=2))
    print(hashes, flush=True)
    log = server / "console.log"
    config = server / "config/bigger-boats.properties"
    config.unlink()  # Only the synthetic six-seat file written in this fresh test directory.
    shutil.copyfile(jar, mods / jar.name)
    for count in (4, 6):
        process = launch(server, args)
        try:
            wait_for(process, log, "Done (", [], 180)
            wait_for(process, log, f"Bigger Boats server started with maxPassengers={count}.", [], 60)
            process.stdin.write(b"stop\n")
            process.stdin.flush()
            if process.wait(timeout=90) or f"maxPassengers={count}" not in config.read_text().splitlines():
                raise RuntimeError(f"Configuration round trip failed at {count}")
        finally:
            close([process])
            shutil.copyfile(log, base / f"config-{count}.log")
        if count == 4:
            config.write_text("maxPassengers=6\n")
    print("BIGGERBOATS_FORGE_CONFIG_PASS default=4 restart=6", flush=True)
    if config_only:
        return
    cp = vanilla_classpath(GAME, INSTALL)
    shutil.copyfile(paths[1], mods / paths[1].name)
    for mode in ("vanilla", "enhanced"):
        directory = base / mode
        directory.mkdir()
        process = launch(server, args, "-Dbiggerboats.rideTest=true",
                         f"-Dbiggerboats.enhanced={str(mode == 'enhanced').lower()}")
        clients = []
        try:
            wait_for(process, log, "Done (", [], 180)
            wait_for(process, log, "Bigger Boats server started with maxPassengers=6.", [], 60)
            for name in names:
                folder = directory / name
                if name == "BoatTest2" and mode == "enhanced":
                    clients.append(enhanced_client(folder, port, paths))
                else:
                    clients.append(client(JAVA, folder, port, cp))
                time.sleep(3)
            result = wait_for(process, log, "BIGGERBOATS_VANILLA_RIDE_TEST_PASS", clients, 360)
            if process.wait(timeout=90) or result.count("BIGGERBOATS_RIDERS ") != 2:
                raise RuntimeError("Missing ride window or unclean shutdown")
            for name in names:
                folder = directory / name
                text = (folder / "console.log").read_text(errors="replace")
                if name == "BoatTest2" and mode == "enhanced":
                    if ("BIGGERBOATS_FORGE_FRAME_PASS riders=6 spacing=0.6 scale=2" not in text
                            or (folder / "config/bigger-boats.properties").exists()
                            or any(installed.sha(folder / "mods" / n) != h for n, h in hashes.items())):
                        raise RuntimeError("Optional client failed the occupied boat check")
                elif "Reloading ResourceManager: vanilla" not in text or f"Connecting to {HOST}, {port}" not in text:
                    raise RuntimeError(f"Missing stock client {name}")
            if (any(installed.sha(mods / n) != h for n, h in hashes.items())
                    or config.read_text() != "maxPassengers=6\n"):
                raise RuntimeError("Server mod or config changed")
            print("BIGGERBOATS_FORGE_RIDE_PASS", mode, flush=True)
        finally:
            close(clients + [process])
            shutil.copyfile(log, directory / "server.log")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eula", type=Path, default=installed.ROOT / "build/neo1211/server/eula.txt")
    parser.add_argument("--config-only", action="store_true")
    parser.add_argument("--release", action="store_true")
    options = parser.parse_args()
    run(options.eula, options.release, options.config_only)
