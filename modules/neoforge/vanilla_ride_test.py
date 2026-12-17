"""Exercise the packaged NeoForge mod using seven stock 1.21.1 game processes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import uuid

MODULE = Path(__file__).resolve().parent
WORK = MODULE.parents[1] / "build/neo1211"
MC = "1.21.1"
NEOFORGE = "21.1.268"
PROFILE = "1.20.2-1.21.1"
LAUNCH_SHA256 = "8942e7efa0785fd42a821d673eec46ce824fa608de9aad70c2ecac88621c1dab"
HOST = "127.0.0.1"
WINDOWS = sys.platform == "win32"


def checked(path, sha1):
    if not path.is_file() or hashlib.sha1(path.read_bytes()).hexdigest() != sha1:
        raise RuntimeError(f"Missing or mismatched Mojang file: {path}")
    return path


def read_manifest(path):
    # Mojang can refresh an asset index without changing any executable input.
    manifest = json.loads(path.read_bytes())
    inputs = [manifest["id"], manifest["mainClass"], manifest["downloads"]["client"], manifest["libraries"]]
    encoded = json.dumps(inputs, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(encoded).hexdigest() != LAUNCH_SHA256 or manifest["assetIndex"]["id"] != "17":
        raise RuntimeError(f"Unexpected Minecraft {MC} launch metadata: {path}")
    return manifest


def vanilla_classpath():
    # Use Loom as a read-only download cache. Only Mojang's manifest supplies the classpath.
    cache = Path(os.environ.get("GRADLE_USER_HOME", Path.home() / ".gradle")).resolve() / "caches"
    loom = cache / "fabric-loom"
    version = loom / MC
    manifest = read_manifest(version / "mojang_minecraft_info.json")
    client = checked(version / "minecraft-client.jar", manifest["downloads"]["client"]["sha1"])
    index = MC + "-" + manifest["assetIndex"]["id"]
    checked(loom / f"assets/indexes/{index}.json", manifest["assetIndex"]["sha1"])
    libraries = []
    system = "windows" if WINDOWS else "linux"
    for entry in manifest["libraries"]:
        rules = entry.get("rules")
        if rules and {"action": "allow", "os": {"name": system}} not in rules:
            continue
        if entry["name"].endswith(("natives-windows-arm64", "natives-windows-x86")):
            continue
        group, artifact, version = entry["name"].split(":")[:3]
        info = entry["downloads"]["artifact"]
        directory = cache / "modules-2/files-2.1" / group / artifact / version / info["sha1"].lstrip("0")
        libraries.append(checked(directory / Path(info["path"]).name, info["sha1"]))
    print(f"Verified Minecraft {MC} client and {len(libraries)} official libraries", flush=True)
    return ["-cp", os.pathsep.join(map(str, libraries + [client])), manifest["mainClass"],
            "--version", MC, "--assetsDir", loom / "assets", "--assetIndex", index]


def stage_server(server, install, port):
    # Keep other worlds, settings, mods and startup flags out of this test.
    if "eula=true" not in (install / "eula.txt").read_text().splitlines():
        raise RuntimeError("Set up a disposable dedicated server first. See gradle/neoforge-porting.md.")
    shutil.copytree(install / "libraries", server / "libraries")
    shutil.copyfile(install / "eula.txt", server / "eula.txt")
    mods = server / "mods"
    mods.mkdir()
    output = MODULE / "build" / PROFILE
    jars = list((output / "libs").glob(f"bigger-boats-neoforge-mc{PROFILE}-*-candidate.jar"))
    if len(jars) != 1:
        raise RuntimeError("Expected one candidate jar. Run clean build rideTestJar first.")
    for jar in [jars[0], output / "probes/bigger-boats-ride-test.jar"]:
        staged = shutil.copy(jar, mods)
        print(f"{jar.name} sha256={hashlib.sha256(Path(staged).read_bytes()).hexdigest()}", flush=True)
    (server / "config").mkdir()
    (server / "config/bigger-boats.properties").write_text("maxPassengers=6\n")
    (server / "server.properties").write_text(f"""server-ip={HOST}
server-port={port}
online-mode=false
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
    player_id = uuid.UUID(bytes=hashlib.md5(f"OfflinePlayer:{folder.name}".encode()).digest(), version=3)
    return start(java, folder, "-Xms128m", "-Xmx960m", "-XX:+UseSerialGC",
                 "-XX:ActiveProcessorCount=2", *classpath, "--gameDir", folder,
                 "--username", folder.name, "--uuid", player_id.hex, "--accessToken", "0",
                 "--userType", "legacy", "--width", "360", "--height", "240",
                 "--quickPlayMultiplayer", f"{HOST}:{port}")


def wait_for(server, log, marker, clients, timeout):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        output = log.read_text(errors="replace")
        if "BIGGERBOATS_VANILLA_RIDE_TEST_FAIL" in output:
            raise RuntimeError(output[output.index("BIGGERBOATS_VANILLA_RIDE_TEST_FAIL"):][:500])
        if marker in output:
            return output
        if server.poll() is not None:
            raise RuntimeError(f"Server exited before {marker}. Check {log}")
        for i, process in enumerate(clients, 1):
            if process.poll() is not None:
                raise RuntimeError(f"BoatTest{i} exited early. Check its console.log")
        time.sleep(0.5)
    raise TimeoutError(f"Waiting for {marker}. Check {log} and the client logs.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", type=Path, default=WORK / "server",
                        help="Disposable NeoForge installation with libraries and accepted EULA")
    args = parser.parse_args()
    if sys.platform not in ("win32", "linux") or platform.machine().lower() not in ("amd64", "x86_64"):
        raise RuntimeError("This test launcher targets x64 Windows and Linux.")
    jdk = os.environ.get("JAVA_HOME_21_X64") or os.environ["JAVA_HOME"]
    java = Path(jdk) / ("bin/java.exe" if WINDOWS else "bin/java")
    classpath = vanilla_classpath()
    WORK.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="ride-", dir=WORK))
    print(f"Test logs in {run}", flush=True)
    server = run / "server"
    log = server / "console.log"
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        port = sock.getsockname()[1]
    stage_server(server, args.install.resolve(), port)
    arg_file = "win_args.txt" if WINDOWS else "unix_args.txt"
    process = start(java, server, "-Xmx2G", "-XX:ActiveProcessorCount=4", "-Dbiggerboats.rideTest=true",
                    f"@libraries/net/neoforged/neoforge/{NEOFORGE}/{arg_file}", "nogui")
    clients = []
    try:
        wait_for(process, log, "Done (", clients, 150)
        wait_for(process, log, "Bigger Boats server started with maxPassengers=6.", clients, 10)
        for i in range(1, 8):
            clients.append(client(java, run / f"BoatTest{i}", port, classpath))
            time.sleep(2)
        output = wait_for(process, log, "BIGGERBOATS_VANILLA_RIDE_TEST_PASS", clients, 240)
        if process.wait(timeout=90) != 0:
            raise RuntimeError("Server did not shut down cleanly")
        for i in range(1, 8):
            client_log = (run / f"BoatTest{i}/console.log").read_text(errors="replace")
            if "Reloading ResourceManager: vanilla" not in client_log or f"Connecting to {HOST}, {port}" not in client_log:
                raise RuntimeError(f"Could not confirm the vanilla launch for BoatTest{i}")
        for line in output.splitlines():
            if "BIGGERBOATS_" in line:
                print(line)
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
