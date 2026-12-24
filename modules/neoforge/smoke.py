"""Launch installed Forge or NeoForge with a packaged mod and a separate test probe."""
import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

if __package__:
    from . import installed
else:
    import installed

MODULE, ROOT, WORK = installed.MODULE, installed.ROOT, installed.WORK
PROFILES, sha = installed.PROFILES, installed.sha


def launch(game, side, profile, jar, probe, eula, run, digest, probe_digest, forge=False):
    nf = profile["runtimes"][game]
    install = (installed.FORGE_WORK if forge else WORK) / "installed" / game
    folder = run / game / side
    mods = folder / "mods"
    mods.mkdir(parents=True)
    staged = Path(shutil.copy(jar, mods))
    staged_probe = Path(shutil.copy(probe, mods))
    if sha(staged) != digest or sha(staged_probe) != probe_digest:
        raise RuntimeError("Artifact changed while staging")
    renderer = "AbstractBoatRenderer" if profile["compat"] == "renderState" else "BoatRenderer"
    args = (installed.server_args(folder, install, nf, eula, game if forge else None) if side == "server"
            else installed.client_args(folder, install, game, nf, forge))
    log = folder / "console.log"
    loader = "FORGE" if forge else "NEOFORGE"
    cmd = installed.command(game, folder, args, "-Dbiggerboats.installedTest=true",
                            f"-Dbiggerboats.renderer={renderer}")
    with log.open("wb") as output:
        with subprocess.Popen(cmd, cwd=folder, env=installed.isolated_env(folder),
                              stdin=subprocess.PIPE if forge and side == "server" else subprocess.DEVNULL,
                              stdout=output, stderr=subprocess.STDOUT) as result:
            try:
                result.wait(timeout=240)
            finally:
                if result.poll() is None:
                    result.kill()
    text = log.read_text(errors="replace")
    marker = f"BIGGERBOATS_{loader}_{side.upper()}_PASS"
    passed = (result.returncode == 0 and marker in text and sha(staged) == digest
              and sha(staged_probe) == probe_digest)
    if forge:
        passed &= f"BIGGERBOATS_FORGE_RUNTIME game={game} forge={nf}" in text
        passed &= not any(error in text for error in ("Mixin apply failed", "InjectionError", "InvalidMixinException",
                           "Missing metadata in pack mod:biggerboats", "Couldn't load mod:biggerboats",
                           "NoSuchMethodError", "NoClassDefFoundError", "Failed to load mod", "ModLoadingException"))
    if side == "server":
        passed &= ("Bigger Boats server started with maxPassengers=6." in text
                   and "BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS riders=6 overflowRejected=true "
                       "seatsSeparated=true driverVerified=true remount=true" in text)
    else:
        passed &= f"{marker} renderer={renderer} geometryThrough=8" in text
    for line in text.splitlines():
        if "Error loading class:" in line and "AbstractBoat" in line:
            passed = False
        if "biggerboats" in line.lower().replace("-", "") and any(key in line for key in
                ["@Mixin target", "Mixin apply failed", "Mixin apply for mod biggerboats failed",
                 "InvalidMixinException", "InjectionError", "Failed to select mixin config"]):
            passed = False
    if not passed:
        print(game, side, f"exit={result.returncode} marker={marker in text} log={log}", flush=True)
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile")
    parser.add_argument("--forge", action="store_true")
    parser.add_argument("--release", action="store_true",
                        help="Test the complete release profile and export its report and console logs")
    parser.add_argument("--games", nargs="+", help="Subset of exact game labels")
    parser.add_argument("--side", choices=["server", "client", "both"], default="both")
    parser.add_argument("--eula", type=Path, default=ROOT / "build/neo1211/server/eula.txt")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    loader = "forge" if args.forge else "neoforge"
    profiles = installed.FORGE_PROFILES if args.forge else PROFILES
    if args.profile not in profiles:
        parser.error(f"Unknown {loader} profile")
    profile = profiles[args.profile]
    games = args.games or list(profile["runtimes"])
    if set(games) - profile["runtimes"].keys() or len(set(games)) != len(games):
        parser.error("Expected distinct game labels from the selected profile")
    output = (installed.FORGE if args.forge else MODULE) / "build" / args.profile
    key = f"{loader}-{args.profile}"
    export = args.release or (args.forge and not args.games and args.side == "both")
    if args.release:
        if profile.get("release") is not True or args.games or args.side != "both":
            parser.error("Release smoke requires an enabled profile, all games and both sides")
        directory = ROOT / "build/release" / key
        [jar] = directory.glob("*.jar")
        if not jar.name.startswith(f"bigger-boats-{loader}-mc{args.profile}-") or jar.name.endswith("-candidate.jar"):
            parser.error(f"Expected the {loader} release jar in {directory}")
    else:
        [jar] = (output / ("candidates" if args.forge else "libs")).glob(f"bigger-boats-{loader}-mc{args.profile}-*-candidate.jar")
    if export:
        evidence = ROOT / ("build/smoke-logs" if args.release else "build/candidate-logs") / key
        evidence.mkdir(parents=True, exist_ok=True)
        (evidence / "report.json").unlink(missing_ok=True)
    digest = sha(jar)
    probe = output / "probes/bigger-boats-installed-test.jar"
    probe_digest = sha(probe)
    sides = ["server", "client"] if args.side == "both" else [args.side]
    run = Path(tempfile.mkdtemp(prefix="smoke-", dir=installed.FORGE_WORK if args.forge else WORK))
    print(run, jar.name, digest, flush=True)

    def check(pair):
        game, side = pair
        try:
            ok = launch(game, side, profile, jar, probe, args.eula, run, digest, probe_digest, args.forge)
        except (OSError, subprocess.TimeoutExpired, RuntimeError) as exc:
            print(game, side, str(exc)[:300], flush=True)
            ok = False
        log = run / game / side / "console.log"
        if export and log.exists():
            shutil.copyfile(log, evidence / f"{game}-{side}.log")
        print(time.strftime("%H:%M:%S"), game, side, "PASS" if ok else "FAIL", flush=True)
        return {"minecraft": game, loader: profile["runtimes"][game], "side": side, "passed": ok}

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(check, [(game, side) for game in games for side in sides]))
    report = {"profile": args.profile, "sha256": digest, "probe_sha256": probe_digest, "checks": results}
    if args.forge:
        report["commit"] = os.getenv("GITHUB_SHA") or subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        report["logs"] = {f"{game}-{side}": sha(path) for game in games for side in sides
                          if (path := run / game / side / "console.log").exists()}
    (run / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    if sha(jar) != digest or sha(probe) != probe_digest or not all(item["passed"] for item in results):
        raise SystemExit(1)
    if export:
        shutil.copyfile(run / "report.json", evidence / "report.json")


if __name__ == "__main__":
    main()
