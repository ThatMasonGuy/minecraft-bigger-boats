# Forge for Bigger Boats

Install one jar on the server. Use Forge's **own** file for the game,
including when a NeoForge jar covers the same game. Only Fabric needs
Fabric API. Players can use vanilla clients. The optional client mod
spaces extra riders and stretches the boat when three or more ride.

## What each build covers

The [manifest](../modules/forge/profiles.json) maps every tested game to
a Forge installer. Its ordered keys supply the exact Minecraft alternatives
in the jar and on both stores. The first and last key form the range label.
The Forge dependency uses a floor for each major Forge line. An accepted
loader version alone does not establish that a combination was tested.

| Range | Build anchor | Class target | Runtime JDK | Installed pairs |
| --- | --- | --- | --- | ---: |
| 1.20-1.20.4 | 1.20.4 / 49.2.13 | 17, SRG | 17 | 5 |
| 1.20.6-1.21.1 | 1.21.1 / 52.1.22 | 17, official names | 21 | 3 |
| 1.21.3-26.4.1 | 1.21.8 / 58.1.26 | 21, official names | 21 on 1.x, 25 on 26.x | 16 |

[Mojang](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json)
lists 26 stable releases from 1.20 through 26.4.1. Neither the
[Forge downloads](https://files.minecraftforge.net/net/minecraftforge/forge/)
nor [Forge Maven](https://maven.minecraftforge.net/net/minecraftforge/forge/maven-metadata.xml)
has builds for 1.20.5 or 1.21.2. These two games are available on
Fabric and NeoForge. The [compatibility table](../COMPATIBILITY.md#forge-release-profiles)
lists all 24 Forge games.

Minecraft releases and Forge build channels are independent. The candidate
client logs reported a Forge beta channel on 1.20, 1.20.3, 1.21, 1.21.6,
1.21.7, 1.21.9, 26.1, 26.1.1, 26.4 and 26.4.1. The 26.4.1 pin is
68.0.1. An additional Windows check of the same 1.3.0 jar passed on
68.0.2. No Minecraft snapshots, pre-releases or release candidates are
included.

## Verified builds

- [Published 1.3.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.3.0)
  from `e680f29`. All three Forge files passed the [48 installed
  checks](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51562415066) again and matched the
  [verified downloads](verification/1.3.0-release.json) on both stores.

- Audited [48 candidate launches](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51545106578)
  on `e598f46` before promotion. The [candidate record](verification/forge-candidates.json)
  includes the [ride results](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51545731170)
  for the identical 1.21.1 jar.
- Rebuilt 1.3.0 at `64e121c` in the [guarded dry run](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51547569858).
  The [rehearsal record](verification/1.3.0-rehearsal.json) lists every
  validation job, jar hash, exact pin and individual log SHA-256. All
  three Forge jars matched the local Windows builds byte for byte.
  The [release ride](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51547574951)
  used the same 1.21.1 release jar. See the [store audit](modrinth-publishing.md#130-dry-run)
  for the retry, comparisons and upload guard.

## Why three files

The [isolated Gradle build](../modules/forge/build.gradle) uses the
existing common config, seat geometry, unit tests, icon and both licenses.
Forge's entry point is `biggerboats`. The shared configuration stays at
`config/bigger-boats.properties`. The mod registers no new content or
network channel. Both sides can load the jar and the native metadata
uses `IGNORE_ALL_VERSION`. Only the client mixin list names a renderer.

- Up to 1.20.4, ForgeGradle 7.0.42 and Renamer 1.1.8 produce SRG classes
  and the Mixin annotation processor generates a refmap. Deploy the staged
  output only. A disposable copy with widened metadata failed on 1.20.6
  at the mapped `m_213801_` target.
- The next group compiles against the installed 1.21.1 client with JDK 21,
  targeting Java 17 bytecode for the older Forge line. It reuses the direct
  `Boat` and `BoatRenderer` mixins. The widened copy failed on 1.21.3
  because the capacity target had moved from `Boat` to `AbstractBoat`.
- The last group shares the NeoForge package selector and capacity mixin
  in a separate mixin configuration. The Forge renderer accepts exactly
  one matching `render` or `submit` injection, including the moved camera
  type. This avoids a MixinExtras dependency. Injecting at the start of
  `ServerLifecycleHooks.handleServerStarting` handles the event bus change
  and reloads config on each server start. The same jar passed the 1.21.11
  package change and the 26.x move to Java 25.

## Setup

Run from the repository root in PowerShell with Python 3.11+, Git and
the checked-in Gradle wrapper. For hosted runs use the signed-in GitHub
CLI. Set `JAVA_HOME_17_X64`, `JAVA_HOME_21_X64` and `JAVA_HOME_25_X64`
to JDK directories. Use JDK 25 for Gradle. This checkout has an optional
ignored helper, `. .\.gradle\github-env.ps1`, that selects the installed
toolchains. Use a disposable server's accepted EULA file.

```powershell
$env:JAVA_HOME = $env:JAVA_HOME_25_X64
$env:Path = "$env:JAVA_HOME\bin;$env:Path"
$env:JAVA_TOOL_OPTIONS = '-XX:ActiveProcessorCount=4'
$eula = (Resolve-Path 'build/neo1211/server/eula.txt').Path
$branch = git branch --show-current
$repo = 'ThatMasonGuy/minecraft-bigger-boats'
git remote get-url origin
git status --short
python -B scripts/forge.py --versions
python -B -m unittest discover -s scripts
```

Check the branch and remote before any dispatch. The version command
compares stable Mojang games, Forge Maven coordinates and Modrinth
loader and game tags. A dash in the newest column means no coordinate.
The guarded dry run resolves CurseForge's numeric labels.

The [shared installer](../modules/neoforge/prepare.py) verifies installer
checksums and Mojang files. It uses isolated launcher profiles under
`build/forge-matrix/installed` and shares downloaded client assets with
NeoForge in `build/neo-matrix`. Keep the installs and smoke runs on the
same filesystem for library hard links. Each test gets a fresh game
directory and a loopback server. Windows needs an interactive desktop.
Use one local launch at a time. The hosted Linux jobs use Xvfb.
Use clean output directories for a new mod version. If the launcher finds
multiple jars, archive older outputs or use a fresh checkout.

## Candidate builds

Use the plain range with Gradle, the launcher and candidate workflow.
For the original pilot range run the following commands after setup.

```powershell
$p = '1.20.6-1.21.1'
python -B modules/neoforge/prepare.py --forge --profile $p --jobs 1
.\gradlew.bat -p modules/forge build installedTestJar "-Pforge_profile=$p" --project-cache-dir ".gradle/forge-$p" --max-workers=3 --no-daemon --console=plain
python -B modules/neoforge/smoke.py $p --forge --eula $eula --jobs 1
python -B scripts/forge.py $p --logs
```

The output is `modules/forge/build/<range>/candidates/*-candidate.jar`.
For a quick probe add `--games 1.21.1 --side server` to the smoke command.
Subsets cannot prove a group. A full run exports `build/candidate-logs/forge-<range>`.
The [package checker](../scripts/forge.py) enforces exact contents, Java
class versions, loader and game metadata, mixins, refmap where needed,
pack formats, icon and licenses. The separate probe checks the runtime
pin, client renderer and geometry through eight riders. A six-rider
server checks overflow, seat spacing, driver control and remounting.
Watcher shutdown workarounds on 51.0.33 and 59.0.5 live only in probes.

## Release builds

Use the setup above. Change `$p` to any enabled key in the manifest.
The build rejects a disabled release. Release smoke always requires every
game on both sides. Build once per group and use the resulting bytes
unchanged. The release filename is
`build/release/forge-<range>/bigger-boats-forge-mc<range>-<version>.jar`.

```powershell
$p = '1.21.3-26.4.1'
python -B modules/neoforge/prepare.py --forge --profile $p --jobs 1
.\gradlew.bat -p modules/forge build installedTestJar "-Pforge_profile=$p" -Pforge_release=true --project-cache-dir ".gradle/forge-$p" --max-workers=3 --no-daemon --console=plain
python -B modules/neoforge/smoke.py $p --forge --release --jobs 1 --eula $eula
python -B scripts/forge.py $p --logs --release
```

All pins, both sides and every log digest must match the report in
`build/smoke-logs/forge-<range>`. Workers and the release job check the
same bytes, including the original validation commit during recovery.
Check GitHub's tested SHA before comparing any local build.

## Seven connected players

The independent [ride harness](../modules/forge/ride.py) exercises 1.21.1
on Forge 52.1.22. It starts the server with only the public jar, checks
the default four seats, edits the file, restarts and checks six. A separate
test mod then observes two rounds on the same world. Seven stock clients
connect first. After restart the same names return with one enhanced Forge
client. The server exercises the normal interaction handler, counts real
client packets, checks the rejected seventh rider, then checks driver
handoff and the freed seat. The enhanced client measures the submitted
boat transform and passenger positions in an occupied frame.

```powershell
$p = '1.20.6-1.21.1'
python -B modules/neoforge/prepare.py --forge --games 1.21.1
.\gradlew.bat -p modules/forge build rideTestJar "-Pforge_profile=$p" -Pforge_release=true --project-cache-dir ".gradle/forge-$p" --max-workers=3 --no-daemon --console=plain
python -B modules/forge/ride.py --release --eula $eula
```

Use `--config-only` for the two server starts without seven client JVMs.
For a candidate omit both release flags. Prefer a hosted display for the
full ride on a memory-constrained machine. This exercises offline loopback
reconnection after restart. It does not test Realms, remote authentication,
every loader combination, manual steering or every rider count in a live
render. Other games have the installed client and dedicated server checks.

## Next stable game

1. Run the setup and discovery commands. Check the exact game JSON's
   Java version and resource pack format. Confirm a stable game and a
   matching installer. Check for changed class names, class file levels,
   Forge loader ranges, event buses, metadata and renderer signatures.
   Update launcher JDK selection in `modules/neoforge/installed.py` if
   necessary.
2. On a working branch start with the widest plausible existing group.
   Add the exact game and Forge version to `runtimes`, rename the range to
   end with the new game, adjust `pack` and set `"release": false` during
   investigation. Keep the published branch unchanged. Update expected
   coverage and selectors in `scripts/test_forge.py` deliberately. That
   regression test currently compares against Fabric's stable set minus
   two gaps. If loaders diverge further, verify each manifest independently.
   Keep a group's existing anchor when possible. Split only on evidence.
3. For the next game at the end of the manifest, take the last key
   dynamically. After setup run the following block once for a targeted
   check and then for the complete candidate. Stop if any command fails.

```powershell
$p = python -B -c "import json; print(next(reversed(json.load(open('modules/forge/profiles.json')))))"
$game = $p.Split('-')[-1]
python -B modules/neoforge/prepare.py --forge --profile $p --jobs 1
.\gradlew.bat -p modules/forge build installedTestJar "-Pforge_profile=$p" --project-cache-dir ".gradle/forge-$p" --max-workers=3 --no-daemon --console=plain
python -B modules/neoforge/smoke.py $p --forge --games $game --jobs 1 --eula $eula
python -B modules/neoforge/smoke.py $p --forge --jobs 1 --eula $eula
python -B scripts/forge.py $p --logs
```

4. Commit the candidate and its checkpoint, push the working branch,
   then dispatch the manual job. Use `-f forge_profiles=all` for all three
   groups. The ride is independent and has its own artifact.

```powershell
git push -u origin $branch
gh workflow run candidate-smoke-validation.yml --repo $repo --ref $branch -f "forge_profiles=$p"
gh workflow run candidate-smoke-validation.yml --repo $repo --ref $branch -f forge_ride=true
```

5. Use the candidate run number printed by GitHub. Check the SHA and
   conclusion, then download the jar, report and logs. This example uses
   the version and manifest from the same checkout as the candidate.

```powershell
$run = Read-Host 'Candidate run number'
gh run watch $run --repo $repo --exit-status
$sha = gh run view $run --repo $repo --json headSha -q .headSha
if ($sha -ne (git rev-parse HEAD)) { throw 'Check the tested commit' }
$dest = "build/audit-$run/$p"
gh run download $run --repo $repo -n "candidate-forge-$p" -D $dest
python -B -c "import sys; sys.path.insert(0,'scripts'); import forge; from pathlib import Path; forge.verify_group('$p', Path('$dest'), commit='$sha')"
```

6. After verifying all members, enable the new group, update the release
   selector test, shared mod version, player notes, compatibility table and
   checkpoint. Repeat the [release commands](#release-builds) with the new
   key. Test and commit the promotion, then run the guarded dry run on the
   pushed commit. Leave out `release_profiles` for all loaders as below.
   For just the changed group append `-f "release_profiles=forge-$p"`.
   Use the release ride when testing multiplayer or shared code changes.

```powershell
python -B -m unittest discover -s scripts
git diff --check
git push -u origin $branch
gh workflow run modrinth-publish.yml --repo $repo --ref $branch -f dry_run=true -f destination=both -f version_type=release -f requested_status=listed
gh workflow run candidate-smoke-validation.yml --repo $repo --ref $branch -f forge_ride_release=true
$run = Read-Host 'Dry run number'
gh run watch $run --repo $repo --exit-status
gh run view $run --repo $repo --json headSha,attempt,conclusion,jobs
gh run download $run --repo $repo -D "build/rehearsal-$run"
python -B scripts/sync_modrinth_page.py
python -B scripts/sync_curseforge_page.py
```

7. Verify the [release plans](modrinth-publishing.md#how-validation-works).
   Check exact games, sides, loader, project, dependencies, notes, names
   and SHA-512 in both plans against the corresponding `validated-*` jar.
   Confirm the live step was skipped and no upload receipts exist. Preserve
   the run, SHA, pins and jar and log digests before artifacts expire.
   For a transient download failure, inspect the job log and retry only
   failed validation jobs after the dry run finishes. Keep uploads and
   [listing changes](modrinth-project-pages.md) separately authorized.
