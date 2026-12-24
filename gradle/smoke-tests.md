# Smoke Tests

The supported Fabric matrix covers 26 stable Minecraft versions across four jars.
All seven stable 26.x launches use one release file and each exact runtime's
matching Fabric API. The previous 1.1.0 runs included 26.3 Snapshot 1.

## Forge release checks

Use the [Forge instructions](forge-porting.md) for candidate and release
commands. Each of the three jars gets a fresh client and dedicated server
per [pin](../modules/forge/profiles.json). The probe checks the installed
game and loader, renderer injection and geometry through eight, plus
six riders, overflow, spacing, driver and remount on the server. A separate
1.21.1 exercise connects seven clients twice and checks the model transform
in a real frame. See the [candidate results](verification/forge-candidates.json).

## NeoForge release checks

The two [enabled profiles](../modules/neoforge/profiles.json) require
14 and 34 installed launches respectively. Follow the [release commands](neoforge-porting.md#verify-the-exact-release-file).
Each report binds the jar and test mod hashes to a client and a server
result for each exact Minecraft and NeoForge pair. The separate
[vanilla multiplayer test](#vanilla-multiplayer) remains a diagnostic.

### Release build evidence

[Release 1.3.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51562415066) verified both NeoForge jars on all
24 clients and dedicated servers. The [release record](verification/1.3.0-release.json)
links each validation job and records the downloaded file hashes.

[Release 1.2.1](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204753150) verified the same
`neoforge-1.21.2-26.4.1` jar on 17 clients and 17 dedicated servers.
Its SHA-256 is `0a0e9a69b7147aadc02daa8417ba31ba924efd0f1aa8e12d61afea3daba2b1a5`.
For 1.20.2 through 1.21.1, see the 1.2.0 results below.

The first joint release, 1.2.0, passed all 46 NeoForge checks in
[publish run 50195356853](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50195356853). Each server used six riders.
The separate [vanilla multiplayer tests](#vanilla-multiplayer) were run
during the port and are outside this count.

| Workflow selector | Clients | Servers | Release jar SHA-256 |
| --- | ---: | ---: | --- |
| `neoforge-1.20.2-1.21.1` | 7 | 7 | `8ac36ac20c463ac92f2c79961c29dda366e136994fce9cffeedd755510c20161` |
| `neoforge-1.21.2-26.4` | 16 | 16 | `148879b388123f01961a48aab4e9bb23bd9f3927e87e59617f92488768eb4124` |

#### Earlier NeoForge rehearsal

On 2026-12-18 in Brisbane, [Actions dry run 50186384159](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50186384159)
verified both release builds at `ec7c24b` on Ubuntu 24.04. Downloaded
both artifacts and checked the 46 console logs against the reports.
The files matched the local Windows builds and the [push build](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50186383752)
byte for byte.

| Workflow selector | Clients | Servers | Release jar SHA-256 |
| --- | --- | --- | --- |
| `neoforge-1.20.2-1.21.1` | 7/7 | 7/7 | `e5e4abd049f2f7fe4178c2897eb21936ede6993720673672e957c8ccafe40feb` |
| `neoforge-1.21.2-26.4` | 16/16 | 16/16 | `d8cec0e8f804c5f5fc85c11e337458211e32ac53d7ffbc0792641f638f2f99c7` |

The workers checked geometry through eight riders and six-player
boarding, overflow rejection, spacing, driver control and remounting.
This run did not repeat the seven-client test or publish any files.
See [store plan verification](modrinth-publishing.md#neoforge-dry-run).

## NeoForge candidates

On 2026-12-17 both local candidates passed the [installed checks](neoforge-porting.md#test-installed-neoforge-clients-and-servers)
with the [exact NeoForge pins](../modules/neoforge/profiles.json). These
hashes identify the original local test jars. The release builds have
different embedded versions and require new results for their own hashes.

| Minecraft range | Clients | Servers | Candidate SHA-256 |
| --- | --- | --- | --- |
| 1.20.2–1.21.1 | 7/7 | 7/7 | `a1c90b8be2cf75a52b6dfa9348ad22a54f0aab1bfcd1c2416482679be2c80f66` |
| 1.21.2–26.4 | 16/16 | 16/16 | `3c2d762109bea735ceb7886b3687aca249f3891c5f6fe4c104cdae8e828c2a12` |

| NeoForge channel at test time | Minecraft versions |
| --- | --- |
| Stable (14) | 1.20.2, 1.20.4, 1.20.6, 1.21, 1.21.1, 1.21.3, 1.21.4, 1.21.5, 1.21.8, 1.21.10, 1.21.11, 26.1.2, 26.2, 26.3 |
| Beta only (9) | 1.20.3, 1.20.5, 1.21.2, 1.21.6, 1.21.7, 1.21.9, 26.1, 26.1.1, 26.4 |

- Each client reached the title screen, detected the injected renderer
  and checked geometry through eight passengers. Each dedicated server
  used temporary survival players to verify six seats, overflow rejection,
  spacing, driver identity and remounting. Each side loaded the candidate
  and a separate test mod. Both had to exit cleanly within three minutes.
- Widening only the old jar's metadata on a disposable copy failed on
  1.21.2. Mixin could no longer find `Boat.getMaxPassengers`. See the
  [split procedure](neoforge-porting.md#how-to-test-a-proposed-split).

### Vanilla multiplayer

The separate [seven-client test](neoforge-porting.md#run-the-seven-client-test)
uses stock game processes. The server supplies interactions. Six clients
ride for 100 ticks, the seventh takes the vacated seat and a new driver
controls the boat for another 100 ticks. These tests do not cover manual
steering or the appearance of occupied boats.

| Minecraft | First login attempts | Rider replies per 100 ticks | Vehicle packets from drivers 1 and 2 |
| --- | --- | --- | --- |
| 1.21.1 | 7/7 | 100–101 input | 101, 100 |
| 1.21.2 | 7/7 | 99–101 rotation | 100, 100 |
| 1.21.8 | 7/7 | 98–101 rotation | 101, 98 |
| 26.3 | 7/7 | 100 rotation | 100, 98 |
| 26.4 diagnostic | 6/7, one reconnect | 98–100 rotation | 100, 100 |
| 26.4.1 diagnostic | 6/7, one reconnect | 98–100 rotation | 100, 100 |

On 26.4.1.0-beta, the first run stopped on a duplicate `vanilla_filter`
during configuration. The diagnostic run reported one reconnect for
BoatTest5 before boarding and exited 2. All seven stock clients then
participated in the ride. Six rode together with 0.6-block spacing,
the seventh was blocked until a seat opened, and control moved from
BoatTest1 to BoatTest2. This is a ride pass with a separate login failure.

The first 26.4 run with the seven names on the allowlist admitted four
clients. Three disconnected during configuration with a NeoForge
`vanilla_filter` error. Repeating with a fresh world and an **empty
mods directory** on 26.4.0.34-beta also admitted four and rejected three.
In the diagnostic run, BoatTest2 reconnected before boarding. All ride
assertions passed, and the launcher returned 2 to flag the failed login.
Include 26.4 in the installed release checks. Retest vanilla login on
the next loader update using the [26.4 diagnostic](neoforge-porting.md#diagnose-264-logins).

## Live Gates

The root `ciValidation` and `publishValidation` tasks run Fabric client
and dedicated-server checks. The joint workflow also runs
[NeoForge](#neoforge-release-checks) and [Forge](#forge-release-checks)
checks when selected. An unfiltered run covers 26 Fabric, 24 NeoForge
and 24 Forge game versions on each side, for 148 launches.

Client pass marker:

```text
BIGGERBOATS_SMOKE_TEST_PASS
```

Server pass marker:

```text
BIGGERBOATS_SERVER_SMOKE_TEST_PASS
```

The release workflow validates profiles concurrently. Each worker saves
the exact jar and logs in its `validated-<profile>` artifact. The upload
job waits for all selected workers and verifies the hashes again.

## Historical Matrix

`gradle/smoke-tests.json` records the exact publish run for each Fabric
game version. The [NeoForge results](#release-build-evidence) use the
release reports from the same workflow. The historical gate uses
`smoke_test_required_minecraft_version_profiles`.
Normal releases repeat the live checks on the selected profiles. For a
CurseForge-only recovery, verify the source run's successful checks and
reuse those exact bytes after matching the listed Modrinth SHA-512.
See [recovery](modrinth-publishing.md#recovery).

## Local Evidence

- 2026-12-18. On Minecraft 26.4.1 with Java 25, tested the 1.2.1 release
  jars with Fabric Loader 0.20.1, Fabric API 0.169.5+26.4.1 and NeoForge
  26.4.1.0-beta. Both clients checked geometry through eight. Both
  servers passed six riders, overflow rejection, seat separation,
  driver control and remount. The [loader range fix](neoforge-porting.md)
  was required for NeoForge to load the jar.

- 2026-12-16. A 26.1.2 build of 1.1.0 with only its Minecraft dependency
  changed passed client geometry and six-player server checks on 26.1,
  26.1.1, 26.1.2, 26.2, 26.3 and 26.4. Fabric rejected 26.3 Snapshot 1.
  The shared test jar had SHA-256
  `08d3ae8e234418173141f97ae031649aed0c808cf257c6edfa6592e38bb25d12`.

- 2026-12-16. A temporary loopback test connected one Minecraft 26.4
  client to a dedicated server. Villagers filled the remaining seats.
  Simulated forward and right input moved and turned the boat with 3,
  4 and 6 aboard. The server confirmed driver ownership, rejected overflow
  and recorded movement and a change of heading. Runs with 4 and 6 seats
  worked without Bigger Boats on the client. With 6 aboard, adjacent
  seats overlapped without the optional client mod and measured 0.6 blocks
  apart with it. These are entity positions, measured without screenshot
  comparisons. The test harness was separate from the published jars.

- 2026-12-16: The revised 1.x jars passed six-player server smoke on
  `1.20`, `1.21.1`, `1.21.2`, `1.21.8` and `1.21.10`. The last run used the jar
  compiled on 1.21.11.
- 2026-12-16: Before regrouping 1.x, all eight 1.1.0 jars passed the six-player
  functional and server smoke checks at their build anchors on `1.20`,
  `1.21.10`, `1.21.11`, `26.1.2`, `26.2`, `26.3-snapshot-1`, `26.3`
  and `26.4`. The 1.1.0 publish runs later covered every patch at four seats.
- 2026-12-16: The 1.1.0 packaged server on Minecraft `26.4` passed with
  limits 1, 3, 6 and 8 and with the generated four-seat default. An
  additional launch with `maxPassengers=potato` logged a warning, preserved
  the file and passed at four. Each run checked boarding, overflow, seat
  positions, driver control, seat reuse and remount. The packaged `26.4`
  client passed `smokeTestSelectedClients` with `geometryTestedThrough=8`
  and did not create a passenger configuration.
- 2026-06-13: `smokeTestSelectedServers` passed for profile `1.21.11`, game
  version `1.21.11`, install set `bigger-boats-server-only`, with marker
  `BIGGERBOATS_SERVER_SMOKE_TEST_PASS` and `maxPassengers=4`.
- 2026-06-13: A prior `smokeTestSelected` attempt used incorrect property names
  and began launching the wider default smoke set before it was stopped. Use
  `biggerboats_smoke_profiles` and `biggerboats_smoke_game_versions`.
- 2026-06-24: `buildAllVersions` passed locally for `1.0.1` across supported
  profiles `1.20-1.20.4`, `1.20.5-1.21.10`, `1.21.11`, `26.1-26.1.2`,
  `26.2`, and `26.3-snapshot-1`.
- 2026-06-24: `smokeTestSelectedServers` passed locally for profiles `26.2`
  and `26.3-snapshot-1`, game versions `26.2` and `26.3-snapshot-1`, install
  set `bigger-boats-server-only`, with marker
  `BIGGERBOATS_SERVER_SMOKE_TEST_PASS` and `maxPassengers=4`.
- 2026-06-24: `smokeTestSelectedClients` passed locally for profiles `26.2`
  and `26.3-snapshot-1`, game versions `26.2` and `26.3-snapshot-1`, install
  set `bigger-boats-client-only`, with marker `BIGGERBOATS_SMOKE_TEST_PASS`
  and `maxPassengers=4`.

## Configurable capacity checks for 1.1.0

Every exact Minecraft version must pass the functional check and load all
required mixin targets. The server test uses a vanilla boat and temporary
survival players. The players call normal
`startRiding` on a running server. The test checks the driver and ordered
positions as each player boards, rejects one extra player, checks control
transfer when the driver exits, and tests seat reuse and the original
driver's remount after the vanilla cooldown. It prints
`BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS` only after all assertions pass.
The test entities never enter the world's persistent entity store.
These tests check which player controls the boat. They do not simulate
keyboard input from a connected multiplayer client.

Use the selected server task with `biggerboats_smoke_max_passengers` to
write a real config in a separate smoke directory per limit. For example,
run the following from the repository root in PowerShell.

```powershell
$checks = @('smokeTestSelectedServers', '-Pbiggerboats_smoke_profiles=26.4',
    '-Pbiggerboats_smoke_game_versions=26.4', '--no-daemon', '--console=plain')
.\gradlew.bat @checks
.\gradlew.bat @checks '-Pbiggerboats_smoke_max_passengers=3'
.\gradlew.bat @checks '-Pbiggerboats_smoke_max_passengers=6'
```

The default run expects four passengers. Each explicit limit from 1 to 8
gets a `-maxN` suffix on the run directory and smoke log. The launcher
checks the reported limit so an unintended fallback cannot pass a custom
case. Client smoke checks the geometry through eight riders without a
server config. It does not verify individual rendered frames.

## Historical stable 26.3/26.4 candidate check

The original candidate check used a vanilla oak boat and five chickens.

Cloud diagnostic evidence (2026-12-11 Brisbane):

- The official Minecraft 26.3 and 26.4 client archives matched the Mojang
  version manifest SHA-1 values. All common/client/26.x-overlay Java sources
  compiled with JDK 25 `javac --release 25 -proc:none` against the exact
  Minecraft and Fabric Loader/API/Mixin dependencies.
- Both exact dedicated server versions launched using the official Fabric
  installer server launcher (1.1.2), Loader 0.20.1 and matching Fabric API,
  with a **test-only** JAR assembled from those compiled classes and expanded
  resources. Both printed `BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS
  riders=4 fifthRejected=true seatsSeparated=true remount=true` followed by the
  normal server smoke marker, stopped cleanly and exited 0. The server listened
  on a loopback-only ephemeral port.
- `javap` confirmed the existing client renderer mixin target method signatures
  and the targeted `PoseStack.scale(FFF)` invocation in both official client
  archives. This is static signature evidence, not visual client validation.
- The cloud sandbox denied the local socket required by Loom platform setup
  and no graphical client could be launched. The diagnostic JAR is not the
  official Gradle release artifact. Actual multiplayer player connections,
  controlling player selection, and frame rendering were not tested.
- Keep these profiles `candidate` and their historical matrix records `pending`
  until `buildRelease` and packaged client/server checks succeed. Re-run the
  historical supported-profile matrix after the wrapper change before publish.

These commands were used during the former 26.3 and 26.4 candidate phase.
For the current group, use the selected commands below.

```bash
./gradlew buildRelease -Pminecraft_version_profile=26.3 --no-daemon --console=plain
./gradlew buildRelease -Pminecraft_version_profile=26.4 --no-daemon --console=plain
./gradlew smokeTestSelectedServers -Pbiggerboats_smoke_profiles=26.3,26.4 -Pbiggerboats_smoke_game_versions=26.3,26.4 --no-daemon --console=plain
./gradlew smokeTestSelectedClients -Pbiggerboats_smoke_profiles=26.3,26.4 -Pbiggerboats_smoke_game_versions=26.3,26.4 --no-daemon --console=plain
```

## Publish Evidence

- 2026-12-24. [Dry run 51557692183](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51557692183) and
  [publish run 51562415066](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51562415066) on the 1.3.0 release commit
  each passed 148 launches. Checked all 296 console logs across
  26 Fabric, 24 NeoForge and 24 Forge versions. Clients tested geometry
  for up to eight riders. Fabric servers tested four riders. NeoForge and
  Forge tested six. All verified overflow, seat separation, driver control
  and remounting. [Connected riders](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51547574951)
  were a separate 1.21.1 check with the identical Forge jar.

- 2026-12-18. Release 1.2.1 passed [dry run 50201511207](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50201511207)
  and [publish run 50204753150](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204753150). Each run covered seven Fabric and 17 NeoForge versions
  on both the client and dedicated server. Checked all 48 logs in each
  run for seat geometry through eight, boarding, overflow rejection,
  separated seats, driver control and remounting. Fabric used four seats
  and NeoForge used six. See [both file pairs](modrinth-publishing.md#publish-history).

- 2026-12-18. Bigger Boats 1.2.0 passed [dry run 50192996080](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50192996080)
  and [publish run 50195356853](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50195356853).
  Each run covered 25 Fabric and 23 NeoForge versions on both sides.
  Checked all 96 logs from each run. Every client tested geometry through
  eight seats. Fabric servers tested four riders and NeoForge servers
  tested six. Each rejected overflow, separated seats, verified driver
  control and allowed remounting. See the [file IDs and SHA-512 hashes](modrinth-publishing.md#publish-history).

- 2026-12-16. Release 1.1.1 passed 25 client and 25 dedicated-server
  launches with four jars. Run `49739763772` validated the full matrix
  and uploaded the first Modrinth jar. Run `49742560259` repeated the
  checks for the remaining three profiles and published them. Each
  client checked geometry through eight seats. Each dedicated server
  checked four riders, overflow, seat separation, driver handoff and
  remount. The [publish table](modrinth-publishing.md#publish-history)
  maps both stores to the original artifacts.

- 2026-12-16. Both the guarded dry runs and the 1.1.0 uploads passed all
  client and server checks. Each server logged the functional pass marker
  at four riders. No Bigger Boats mixin targets were missing. The
  [publish table](modrinth-publishing.md#publish-history) records all run IDs.

- 2026-06-24: GitHub Actions run `28088910843` attempt 2 completed the real
  `modrinth publish` workflow with `dry_run=false`, `version_type=release`, and
  `requested_status=listed` from commit
  `fe4617029325685b16b2d83ca85fd6100a52a9ed`.
- The `1.0.1` publish gate built all supported profile jars, ran client and
  dedicated-server smoke for every supported profile/game-version pair, printed
  `BIGGERBOATS_SMOKE_TEST_PASS` and `BIGGERBOATS_SERVER_SMOKE_TEST_PASS`, and
  uploaded the release jars to Modrinth.
- The first attempt of run `28088910843` failed before upload because the
  `1.20.2` client smoke setup hit a transient Loom/Minecraft download error;
  rerunning the failed job succeeded without code changes.
- GitHub Actions run `28088906432` completed the normal `build` workflow for the
  `1.0.1` publish commit.
- Published `1.0.1` Modrinth version ids:
  - `1.0.1+mc1.20-1.20.4`: `aTLCkiqE`
  - `1.0.1+mc1.20.5-1.21.10`: `C13qBFnM`
  - `1.0.1+mc1.21.11`: `638gxoL5`
  - `1.0.1+mc26.1-26.1.2`: `ViIEU5Hi`
  - `1.0.1+mc26.2`: `7jcZxjqL`
  - `1.0.1+mc26.3-snapshot-1`: `gNaGk4dn`
- 2026-06-13: GitHub Actions run `27429801346` completed the real
  `modrinth publish` workflow with `dry_run=false`, `version_type=release`, and
  `requested_status=listed`.
- The publish gate built all supported profile jars, ran client and
  dedicated-server smoke for every supported profile/game-version pair, printed
  `BIGGERBOATS_SMOKE_TEST_PASS` and `BIGGERBOATS_SERVER_SMOKE_TEST_PASS`, and
  uploaded the release jars to Modrinth.
- GitHub Actions run `27429795249` was rerun after a transient Fabric Loom
  download failure and completed the normal `build` workflow successfully.

## Commands

```powershell
.\gradlew.bat smokeTestSelected "-Pbiggerboats_smoke_profiles=26.1-26.4.1"
.\gradlew.bat smokeTestSelectedClients "-Pbiggerboats_smoke_profiles=1.21.9-1.21.11" "-Pbiggerboats_smoke_game_versions=1.21.11"
.\gradlew.bat smokeTestSelectedServers "-Pbiggerboats_smoke_profiles=1.21.9-1.21.11" "-Pbiggerboats_smoke_game_versions=1.21.11"
.\gradlew.bat smokeTestSelected "-Pbiggerboats_smoke_profiles=1.21.9-1.21.11" "-Pbiggerboats_smoke_game_versions=1.21.11"
.\gradlew.bat ciValidation --no-daemon --console=plain
```

Accepted install sets:

- `bigger-boats-client-only`
- `bigger-boats-server-only`

For Linux/headless CI:

```bash
./gradlew ciValidation -Pbiggerboats_smoke_xvfb=true --no-daemon --console=plain
```
