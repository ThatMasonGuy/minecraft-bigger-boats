"""Exercise a packaged NeoForge candidate using seven stock game processes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import uuid

from installed import PROFILES, WORK as MATRIX, java_for, wanted

MODULE = Path(__file__).resolve().parent
WORK = MODULE.parents[1] / "build/neo1211"
# Only enable games whose rider packet behavior and stock launch inputs were reviewed.
LAUNCH = {
    "1.21.1": ("17", "8942e7efa0785fd42a821d673eec46ce824fa608de9aad70c2ecac88621c1dab"),
    "1.21.2": ("18", "9b92be459ddb5f765b3dd1237c90ca25f6fd0436eb51f06f42935b9841faec60"),
    "1.21.8": ("26", "e621cbb21ebcfe50ad659c35a83c20b2c6b716cc2a1ca6c262a5d7845138a41b"),
    "26.3": ("34", "8086af871d40fb0caf67a5f5360504545f8ad1befc8b00ac761d903d35c8356d"),
    "26.4": ("36", "49135942ea4e80d1f6b1e121b6d810d995eb326fb9c33a0735fefe197526f6d3"),
    "26.4.1": ("36", "75bffa290de1149670dc1a029b407a05f9927a62a1816c0b1f123278b9b18bc4"),
}
HOST = "127.0.0.1"
WINDOWS = sys.platform == "win32"


def checked(path, sha1):
    if not path.is_file() or hashlib.sha1(path.read_bytes()).hexdigest() != sha1:
        raise RuntimeError(f"Missing or mismatched Mojang file: {path}")
    return path


def read_manifest(path, mc="1.21.1"):
    # Mojang can refresh an asset index without changing any executable input.
    manifest = json.loads(path.read_bytes())
    inputs = [manifest["id"], manifest["mainClass"], manifest["downloads"]["client"], manifest["libraries"]]
    encoded = json.dumps(inputs, sort_keys=True, separators=(",", ":")).encode()
    index, digest = LAUNCH[mc]
    if hashlib.sha256(encoded).hexdigest() != digest or manifest["assetIndex"]["id"] != index:
        raise RuntimeError(f"Unexpected Minecraft {mc} launch metadata: {path}")
    return manifest


def vanilla_classpath(mc):
    # Keep the original Loom cache for 1.21.1. Only Mojang's manifest supplies the classpath.
    cache = Path(os.environ.get("GRADLE_USER_HOME", Path.home() / ".gradle")).resolve() / "caches"
    loom = mc == "1.21.1"
    if loom:
        version = cache / "fabric-loom" / mc
        assets = cache / "fabric-loom/assets"
        manifest = read_manifest(version / "mojang_minecraft_info.json", mc)
        jar = version / "minecraft-client.jar"
    else:
        version = MATRIX / "installed" / mc / "versions" / mc
        assets = MATRIX / "assets"
        manifest = read_manifest(version / f"{mc}.json", mc)
        jar = version / f"{mc}.jar"
    client = checked(jar, manifest["downloads"]["client"]["sha1"])
    index = (mc + "-" if loom else "") + manifest["assetIndex"]["id"]
    checked(assets / f"indexes/{index}.json", manifest["assetIndex"]["sha1"])
    libraries = []
    for entry in manifest["libraries"]:
        if not wanted(entry):
            continue
        info = entry["downloads"]["artifact"]
        if loom:
            group, artifact, number = entry["name"].split(":")[:3]
            directory = cache / "modules-2/files-2.1" / group / artifact / number / info["sha1"].lstrip("0")
            path = directory / Path(info["path"]).name
        else:
            path = MATRIX / "mc-libs" / info["path"]
        libraries.append(checked(path, info["sha1"]))
    print(f"Verified Minecraft {mc} client and {len(libraries)} official libraries", flush=True)
    jvm = ["--enable-native-access=ALL-UNNAMED"] if mc.startswith("26.") else []
    return [*jvm, "-cp", os.pathsep.join(map(str, libraries + [client])), manifest["mainClass"],
            "--version", mc, "--assetsDir", assets, "--assetIndex", index]


def test_id(name):
    return uuid.UUID(bytes=hashlib.md5(f"OfflinePlayer:{name}".encode()).digest(), version=3)


def stage_server(server, install, port, profile, eula):
    # Keep other worlds, settings, mods and startup flags out of this test.
    if "eula=true" not in eula.read_text().splitlines():
        raise RuntimeError("Set up a disposable dedicated server first. See gradle/neoforge-porting.md.")
    shutil.copytree(install / "libraries", server / "libraries")
    shutil.copyfile(eula, server / "eula.txt")
    mods = server / "mods"
    mods.mkdir()
    output = MODULE / "build" / profile
    jars = list((output / "libs").glob(f"bigger-boats-neoforge-mc{profile}-*-candidate.jar"))
    if len(jars) != 1:
        raise RuntimeError("Expected one candidate jar. Run clean build rideTestJar first.")
    for jar in [jars[0], output / "probes/bigger-boats-ride-test.jar"]:
        staged = shutil.copy(jar, mods)
        print(f"{jar.name} sha256={hashlib.sha256(Path(staged).read_bytes()).hexdigest()}", flush=True)
    (server / "config").mkdir()
    (server / "config/bigger-boats.properties").write_text("maxPassengers=6\n")
    names = [f"BoatTest{i}" for i in range(1, 8)]
    (server / "whitelist.json").write_text(json.dumps([{"name": n, "uuid": str(test_id(n))} for n in names]))
    (server / "server.properties").write_text(f"""server-ip={HOST}
server-port={port}
online-mode=false
white-list=true
enforce-secure-profile=false
max-players=7
difficulty=peaceful
spawn-protection=0
spawn-animals=false
view-distance=3
simulation-distance=3
sync-chunk-writes=false
level-type=minecraft:flat
level-seed=1701
generate-structures=false
generator-settings={{"layers":[{{"block":"minecraft:bedrock","height":1}},{{"block":"minecraft:grass_block","height":1}}],"biome":"minecraft:plains"}}
""")


def start(java, folder, *args):
    env = os.environ.copy()
    for key in ["_JAVA_OPTIONS", "JDK_JAVA_OPTIONS", "JAVA_TOOL_OPTIONS", "CLASSPATH"]:
        env.pop(key, None)
    with (folder / "console.log").open("wb") as log:
        return subprocess.Popen([java, *args], cwd=folder, env=env, stdin=subprocess.DEVNULL,
                                stdout=log, stderr=subprocess.STDOUT)


def client(java, folder, port, classpath):
    folder.mkdir()
    (folder / "options.txt").write_text("""version:3955
onboardAccessibility:false
skipMultiplayerWarning:true
joinedFirstServer:true
pauseOnLostFocus:false
enableVsync:false
soundCategory_master:0.0
renderDistance:2
simulationDistance:5
maxFps:15
graphicsMode:0
mipmapLevels:0
tutorialStep:none
""")
    # Distinct local test identities. No launcher accounts or credentials.
    player_id = test_id(folder.name)
    return start(java, folder, "-Xms128m", "-Xmx960m", "-XX:+UseSerialGC",
                 "-XX:ActiveProcessorCount=2", *classpath, "--gameDir", folder,
                 "--username", folder.name, "--uuid", player_id.hex, "--accessToken", "0",
                 "--userType", "legacy", "--width", "360", "--height", "240",
                 "--quickPlayMultiplayer", f"{HOST}:{port}")


def wait_for(server, log, marker, clients, timeout, reconnect=None):
    end = time.monotonic() + timeout
    handled = 0
    while time.monotonic() < end:
        output = log.read_text(errors="replace")
        if "BIGGERBOATS_VANILLA_RIDE_TEST_FAIL" in output:
            raise RuntimeError(output[output.index("BIGGERBOATS_VANILLA_RIDE_TEST_FAIL"):][:500])
        if marker in output:
            return output
        if "Disconnecting BoatTest" in output:
            raise RuntimeError(f"Client rejected or disconnected early. Check {log}")
        failures = [line for line in output.splitlines() if "lost connection:" in line]
        for line in failures[handled:]:
            # Only the pre-join NeoForge filter failure observed on 26.4 and 26.4.1.
            match = re.search(r"ServerConfigurationPacketListenerImpl\]: BoatTest([1-7]) .*"
                              r"lost connection: Network Protocol Error", line)
            filter_error = "VanillaConnectionNetworkFilter" in output or "neoforge:vanilla_filter" in output
            if not reconnect or not match or not filter_error:
                raise RuntimeError(line)
            number = int(match[1])
            if f"BoatTest{number} joined the game" in output:
                raise RuntimeError(line)
            reconnect(number)
            handled += 1
        if server.poll() is not None:
            raise RuntimeError(f"Server exited before {marker}. Check {log}")
        for i, process in enumerate(clients, 1):
            if process.poll() is not None:
                raise RuntimeError(f"BoatTest{i} exited early. Check its console.log")
        time.sleep(0.5)
    raise TimeoutError(f"Waiting for {marker}. Check {log} and the client logs.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", choices=LAUNCH, default="1.21.1")
    parser.add_argument("--diagnose-rejoins", action="store_true",
                        help="Retry 26.4/26.4.1 filter failures before join. Exit 2 if any retries were needed.")
    parser.add_argument("--install", type=Path, help="Disposable NeoForge server installation")
    parser.add_argument("--eula", type=Path, help="Accepted EULA from a disposable test server")
    args = parser.parse_args()
    if sys.platform not in ("win32", "linux") or platform.machine().lower() not in ("amd64", "x86_64"):
        raise RuntimeError("This test launcher targets x64 Windows and Linux.")
    mc = args.game
    if args.diagnose_rejoins and mc not in {"26.4", "26.4.1"}:
        parser.error("--diagnose-rejoins is only for the 26.4 and 26.4.1 login issue")
    [profile] = [key for key, data in PROFILES.items() if mc in data["runtimes"]]
    nf = PROFILES[profile]["runtimes"][mc]
    if mc == "1.21.1" and not os.environ.get("JAVA_HOME_21_X64"):
        java = Path(os.environ["JAVA_HOME"]) / ("bin/java.exe" if WINDOWS else "bin/java")
    else:
        java = java_for(mc)
    classpath = vanilla_classpath(mc)
    work = WORK if mc == "1.21.1" else MATRIX
    work.mkdir(parents=True, exist_ok=True)
    install = args.install or (WORK / "server" if mc == "1.21.1" else MATRIX / "installed" / mc)
    eula = args.eula or (install / "eula.txt" if args.install else WORK / "server/eula.txt")
    run = Path(tempfile.mkdtemp(prefix="ride-", dir=work))
    print(f"Test logs in {run}", flush=True)
    server = run / "server"
    log = server / "console.log"
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        port = sock.getsockname()[1]
    stage_server(server, install.resolve(), port, profile, eula)
    arg_file = "win_args.txt" if WINDOWS else "unix_args.txt"
    process = start(java, server, "-Xmx2G", "-XX:ActiveProcessorCount=4", "-Dbiggerboats.rideTest=true",
                    f"@libraries/net/neoforged/neoforge/{nf}/{arg_file}", "nogui")
    clients = []
    folders = [run / f"BoatTest{i}" for i in range(1, 8)]
    retries = 0

    def reconnect(number):
        nonlocal retries
        if retries >= 14:
            raise RuntimeError("Too many failed logins")
        retries += 1
        print(f"{mc} login failure for BoatTest{number}, reconnect {retries}", flush=True)
        old = clients[number - 1]
        if old.poll() is None:
            old.terminate()
            old.wait(timeout=10)
        folder = run / f"retry-{retries}" / f"BoatTest{number}"
        folder.parent.mkdir()
        folders[number - 1] = folder
        clients[number - 1] = client(java, folder, port, classpath)

    try:
        wait_for(process, log, "Done (", clients, 150)
        # 26.4.1 can spend more than ten seconds saving chunks after printing Done.
        wait_for(process, log, "Bigger Boats server started with maxPassengers=6.", clients, 60)
        for folder in folders:
            clients.append(client(java, folder, port, classpath))
            time.sleep(2)
        output = wait_for(process, log, "BIGGERBOATS_VANILLA_RIDE_TEST_PASS", clients, 240,
                          reconnect if args.diagnose_rejoins else None)
        if process.wait(timeout=90) != 0:
            raise RuntimeError("Server did not shut down cleanly")
        for folder in folders:
            client_log = (folder / "console.log").read_text(errors="replace")
            if "Reloading ResourceManager: vanilla" not in client_log or f"Connecting to {HOST}, {port}" not in client_log:
                raise RuntimeError(f"Could not confirm the vanilla launch for {folder.name}")
        for line in output.splitlines():
            if "BIGGERBOATS_" in line:
                print(line)
        if retries:
            print(f"Ride completed after {retries} reconnects. Initial login failed.")
            raise SystemExit(2)
    finally:
        for child in clients + [process]:
            if child.poll() is None:
                child.terminate()
                try:
                    child.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait()


if __name__ == "__main__":
    main()
