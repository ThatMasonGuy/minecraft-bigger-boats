# Adding NeoForge alongside Fabric

Use this guide with [issue #7](https://github.com/ThatMasonGuy/minecraft-bigger-boats/issues/7).
Start with the [build matrix](#build-matrix) for the current ranges,
the [release checks](#verify-the-exact-release-file) to verify a jar and
the [release workflow](modrinth-publishing.md) to rehearse both stores.
The [1.2.0 release record](modrinth-publishing.md#publish-history) links the
full rehearsal, the successful joint publish and all six pairs of files.
The original 1.21.1 experiment is retained below.

## Start with a behavior that can fail

For Bigger Boats, configure six seats on a dedicated server. Connect six
unmodified clients at once. Confirm they stay aboard one vanilla boat,
reject a seventh rider, then vacate and reuse a seat. A successful title
screen or six server-created entities alone cannot establish that result.

When adapting another mod, write down its equivalent user-visible check
first. Identify any new registries, custom packets or client resources
before promising that an unmodified client can join. Bigger Boats uses
vanilla entities and their existing passenger synchronization.

## Separate the loader boundary

1. Inventory loader imports, mod metadata, resource expansion, launch
   tasks and publication assumptions. For example, search for
   `net.fabricmc`, `fabric.mod.json`, `fabric.addMods` and `fabric-api`.
2. Put code with no loader dependencies in a shared source directory.
   Here `src/common/java` contains the configuration parser, seat math and
   `BiggerBoats.serverStarting(Path)`. Each loader compiles these sources
   into its own jar. No extra library is required at runtime.
3. Keep loader callbacks small. Fabric's `BiggerBoatsFabric` gets the config
   directory from Fabric Loader at `SERVER_STARTING`. Call the same shared
   method at logical server start on every loader. This covers dedicated
   servers and reopening an integrated world. A client joining someone
   else's server should never supply the seat limit.
4. Group vanilla mixins by Minecraft API and method descriptors. Start by
   sharing the existing overlay. Prove it with the packaged jar on the
   target loader before splitting sources. For 1.21.1 the relevant group
   is `src/compat/1.20-1.21.1`.

## Protect the working Fabric build

Run from the repository root with JDKs 17, 21 and 25 available.

```powershell
.\gradlew.bat buildAllVersions --no-daemon --console=plain
.\gradlew.bat smokeTestSelected "-Pbiggerboats_smoke_profiles=1.20-1.21.1" "-Pbiggerboats_smoke_game_versions=1.21.1" "-Pbiggerboats_smoke_max_passengers=6" --no-daemon --console=plain
```

The first command covers the released profiles. The second checks the
packaged Fabric jar on the same game version as the prototype. See the
[smoke guide](smoke-tests.md) for what each marker proves.

## Build matrix

| Minecraft | Anchor | Mod bytecode | Runtime JDK | Boat API |
| --- | --- | --- | --- | --- |
| 1.20.2–1.21.1 | 1.21.1 | 17 | 17 through 1.20.4, then 21 | Direct boat and renderer |
| 1.21.2–26.4.1 | 1.21.8 | 21 | 21 through 1.21.11, then 25 | Abstract boat and render state |

The [profile list](../modules/neoforge/profiles.json) records the compile
anchor, class file target, source group and exact NeoForge runtime pins.
Use `-Pneo_profile` to select one profile. Quote the whole argument in
PowerShell. The default remains the 1.21.1 anchor. Each profile writes to
`modules/neoforge/build/<profile>/`. The `-candidate` suffix keeps these
unpublished files distinct from release builds.

### Produce release jars

The [push and PR workflow](../.github/workflows/build.yml) runs the four
Fabric builds and a separate Gradle invocation per enabled NeoForge range.
Only profiles with `"release": true` participate. A new experimental
profile can stay in the same file without this flag. The Gradle project
also checks the flag when `-Pneo_release=true` is requested.

```powershell
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.20.2-1.21.1" -Pneo_release=true --project-cache-dir .gradle/neoforge-early --no-daemon --console=plain
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.21.2-26.4.1" -Pneo_release=true --project-cache-dir .gradle/neoforge-modern --no-daemon --console=plain
```

The release build uses the root `mod_version` in the filename and both
TOML formats. Its only installable output goes directly to
`build/release/neoforge-<range>/`. The test mod stays in the module's
`build/<range>/probes/`. Never rename a candidate to remove its suffix.
The embedded version and the file digest would still identify a candidate.

### Verify the exact release file

After the release builds, run these commands from the root. Use the JDK,
graphics and EULA setup from the [installed test procedure](#test-installed-neoforge-clients-and-servers).

```powershell
python -B modules/neoforge/prepare.py --profile 1.20.2-1.21.1 --jobs 2
python -B modules/neoforge/smoke.py 1.20.2-1.21.1 --release --jobs 2
python -B modules/neoforge/prepare.py --profile 1.21.2-26.4.1 --jobs 2
python -B modules/neoforge/smoke.py 1.21.2-26.4.1 --release --jobs 2
```

Each worker needs one jar in its own release directory. Use a fresh
checkout or move older outputs out of that directory before testing.
`--release` ignores candidate outputs and rejects a game subset or
single side. Preparation may be limited to the worker's profile.
The launcher hashes both jars before and after the tests, verifies
each staged copy and requires the six-rider server and client geometry
markers. Only a complete run exports `report.json` alongside the logs
in `build/smoke-logs/neoforge-<range>/`. A failed launch leaves the
individual logs and a private report under `build/neo-matrix/smoke-*/`.
The release artifact must exclude worlds, libraries and the test mod.

### Choose runtime pins

The [NeoForge catalog](https://maven.neoforged.net/releases/net/neoforged/neoforge/)
starts this loader family at Minecraft 1.20.2. Select the latest stable
build for each exact game. When only beta builds exist, record the
exact pin, verify it on both sides and document its limitations.
See [NeoForge versioning](https://docs.neoforged.net/docs/gettingstarted/versioning/).

The Java 21 toolchain resolves 1.21.1's Java 21 dependencies while
`compileJava.options.release = 17` keeps the mod usable on Java 17.
Tell Gradle to resolve the compile and runtime classpaths for the anchor
JDK to avoid rejecting NeoForge's Java 21 components. Keep the mixin
level in sync with the bytecode target.

Through 1.20.4 the loader reads [mods.toml](https://docs.neoforged.net/docs/1.20.4/gettingstarted/modfiles/).
Newer loaders use `neoforge.mods.toml`. Generate both from a single
template for a jar spanning the change. Each file lists only its own
games as a Maven union of exact versions. For each game, the tested
NeoForge build sets the lower bound and the next version line is excluded.
Only the pins have been exercised. Keep snapshots out of the game list.

When the next NeoForge line begins at build zero, check Maven's version
ordering. It sorts `26.4.1.0-beta` before `26.4.1`, so the original upper
bound for the previous line overlapped the new lower bound. Both installed
launches failed during mod discovery. Use the first pinned zero prerelease
as the exclusive upper bound of the previous interval and the inclusive
lower bound of the new one. Gradle tracks the expanded TOML fields as
inputs so changing the range logic also invalidates cached metadata.

## How to test a proposed split

1. Inspect the installed classes, including parameter types, return types
   and the owner of each injected method. Compare named classes on
   NeoForge. The Fabric intermediary names can hide package moves.
2. In a disposable copy only, widen the dependency metadata to admit
   the adjacent game. Keep all class bytes intact. Run the installed
   test with the probe for the target game. Never publish this copy.
3. Record the first failure. Here the 1.21.1 jar on a 1.21.2 server
   failed to find `getMaxPassengers` on `Boat`. The method moved to
   `AbstractBoat`. The direct renderer and passenger positioning hook
   also changed. Keep the two distinct vanilla APIs in separate builds.
4. Where the behavior is unchanged, isolate the exact API differences.
   A version change alone cannot establish a new build boundary.
   Repeat the entire group with the final bytes after any change.

### One render-state jar

The [NeoForge render-state sources](../modules/neoforge/src/renderState)
share configuration and seat math with Fabric. The server keeps vanilla's
returned attachment height and changes only the horizontal offsets.
Three changes affect the mod itself. A fourth affects only the test.

| First game | Change | Compatibility check |
| --- | --- | --- |
| 1.21.9 | The renderer switched from `render` to `submit` | Target the two named descriptors and capture the state and pose stack with the bundled MixinExtras `@Local(argsOnly = true)`. |
| 1.21.11 | `AbstractBoat` moved to `vehicle.boat` | `BoatTargets` checks for exactly one class through Mixin's bytecode provider before selecting its target. The handler uses the common `Entity` API. |
| 26.1 | `CameraRenderState` moved to `state.level` | Include the new submit descriptor. Require exactly one stretch injection, without linking the camera type to the handler. |
| 26.2 | The oak boat constant moved to `EntityTypes` | The installed test looks up the oak boat in the registry by description ID. No change to gameplay code. |

Listing two targets under `@Pseudo` alone logged a missing class on
every startup. The plugin filters out the absent class before resolution.
Use `getClassNode(name)`. Asking for untransformed bytecode with
`getClassNode(name, false)` made ModLauncher skip the mixin configuration.
In that negative test the server exited zero, but the third rider failed
to board. Always check the functional marker and the loader log.

## Keep the two Gradle projects independent

The [NeoForge build](../modules/neoforge/build.gradle) uses the repository
wrapper with its own settings. Gradle's `-p` selects the project before
plugin resolution. This keeps ModDevGradle away from Loom and lets
Fabric-only CI run without downloading NeoForge. The separate build reads
the existing group, artifact base name and version from the root properties.
The original prototype used a single exact game and loader pin.

| Input | Choice for the first prototype |
| --- | --- |
| Tooling | Java 21, ModDevGradle 2.0.150, NeoForge 21.1.268 |
| Supported by the prototype metadata | Minecraft 1.21.1 and the exact NeoForge build above |
| Entry point | `@Mod("biggerboats")` in `BiggerBoatsNeoForge` |
| Server lifecycle | `ServerStartingEvent` on `NeoForge.EVENT_BUS` with `FMLPaths.CONFIGDIR.get()` |
| Shared configuration | `config/bigger-boats.properties` on both loaders |
| Resources | [NeoForge TOML](../modules/neoforge/src/main/resources/META-INF/neoforge.mods.toml), the two existing mixin configs and the icon |

Use the [1.21.1 MDK](https://github.com/NeoForgeMDKs/MDK-1.21.1-ModDevGradle)
and [mod file reference](https://docs.neoforged.net/docs/1.21.1/gettingstarted/modfiles/)
for loader details. NeoForge IDs cannot contain hyphens. Keep existing
config filenames independent of the new loader ID. For mods with saved
registries, audit resource namespaces before choosing a different ID.
Both mixin configs are registered via `[[mixins]]`. Only the `client` list
references the renderer so dedicated servers can load the same jar.

From the repository root, run

```powershell
.\gradlew.bat -p modules/neoforge clean build --no-daemon --console=plain
```

The build runs the shared JUnit tests and checks the actual contents of
`modules/neoforge/build/<profile>/libs/`. Each jar contains shared classes,
one NeoForge entry point and two mixins. Only the second profile also
includes the `BoatTargets` mixin plugin. A Fabric entry point,
test class, missing resource or unresolved metadata token fails the check.
Standalone JUnit does not inherit the game runtime's SLF4J provider. Keep
the logging test dependency scoped to `testRuntimeOnly`.

## Check the installed server first

1. In an empty disposable directory, use Java 21 and the
   [official installer](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/).
   Verify the installer checksum from that directory and run
   `java -jar neoforge-21.1.268-installer.jar --installServer`. Follow the
   [server setup](https://docs.neoforged.net/user/docs/server/) for the EULA.
2. Copy only the prototype jar into `mods/`. Set `server-ip=127.0.0.1` before
   starting the server. Use a fresh world. Never test in a live instance.
3. Start with `run.bat nogui` on Windows or `./run.sh nogui` on Linux.
   Wait for `Done`, confirm the startup log reports `maxPassengers=4` and
   check that the file was generated. Send `stop` and wait for shutdown.
4. Set `maxPassengers=6` and restart. Confirm the startup log reports six
   and the file is unchanged. Check the log for missing mixin targets and
   client class errors even if the server appears to start.

## Test installed NeoForge clients and servers

Use [prepare.py](../modules/neoforge/prepare.py) for stock installations
and [smoke.py](../modules/neoforge/smoke.py) for the probes. Set
`JAVA_HOME_17_X64`, `JAVA_HOME_21_X64` and `JAVA_HOME_25_X64`. Use
Python 3.11+, an x64 graphics session and a filesystem supporting hard
links. Windows was used for these tests. The scripts run from the root.

```powershell
python -B modules/neoforge/prepare.py --jobs 2
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.20.2-1.21.1" --project-cache-dir modules/neoforge/.gradle/early --no-daemon --console=plain
python -B modules/neoforge/smoke.py 1.20.2-1.21.1 --jobs 2
.\gradlew.bat -p modules/neoforge build installedTestJar "-Pneo_profile=1.21.2-26.4.1" --project-cache-dir modules/neoforge/.gradle/modern --no-daemon --console=plain
python -B modules/neoforge/smoke.py 1.21.2-26.4.1 --jobs 2
```

- Keep the Gradle project caches separate so switching profiles preserves
  the other anchor's task history. Stop at the first failing command.
- Both scripts accept `--games 1.20.2 1.21.1` for focused runs. Smoke
  also accepts `--side client` or `--side server`. By default it runs
  both sides and copies the accepted EULA from `build/neo1211/server/eula.txt`.
  Use `--eula <path>` for another test server. The scripts never change the
  user's launcher profile or accept the EULA.
- The installer and game files live under `build/neo-matrix/`. Allow
  several GB of disk and a network connection on first use. Preparation
  checks the official installer SHA-256 and Mojang download hashes.
  It also works on 20.2.93, 20.3.8-beta and 20.5.21-beta where the
  Gradle module metadata needed by ModDevGradle is missing.
- Each smoke run creates fresh directories. The client inherits game
  libraries, with NeoForge's replacements taking precedence. Pass the
  actual vanilla jar basename to the old bootstrap launcher's ignore list.
  Using the loader ID there loads two copies of Minecraft. Offline test
  identities can generate unrelated Realms authentication messages.
- The probe in `build/<profile>/probes/` is never part of the mod jar.
  Its title-screen check verifies the injected renderer and geometry
  through eight. Its loopback server runs the shared six-rider assertions
  against temporary survival players. Some NeoForge `FakePlayer` versions
  override `startRiding` and refuse even the first seat. Use the vanilla
  test fixtures and preserve the normal capacity check.
- Require exit zero and both sides for every label in one profile's
  `smoke-*/report.json`. Inspect the side's `console.log` for startup
  errors. Check the loader, test and mod hashes before comparing results.
  The installed tests use temporary players. The separate check below
  measures passenger synchronization with actual vanilla clients.

The first two clients required `pack.mcmeta` for both the mod and probe.
Without it they showed loading warnings and never reached the title screen.
The [smoke evidence](smoke-tests.md#neoforge-candidates) records the
final hashes, runtime pins and observed limits.

## Run the seven-client test

Use the repository root for these commands. The five games need Python
3.11+, Java 21 and 25, a graphics session and enough memory for a 2 GiB server
and seven 960 MiB client heaps plus the native game and OS. Allow about
16 GiB free. The launcher supports x64 Windows and Linux layouts. The
recorded run used Windows and Python 3.12.

1. Run the focused Fabric smoke command above to populate Loom's 1.21.1
   client, library and asset caches. Use the same `GRADLE_USER_HOME` for
   the test. Set `JAVA_HOME_21_X64` and `JAVA_HOME_25_X64` to the
   corresponding JDK directories.
2. Put the disposable server installation from the previous section in
   `build/neo1211/server/`, or pass its folder with `--install <directory>`.
   This is the default 1.21.1 installation. For the newer games run
   `prepare.py` first. The launcher uses the selected server's `libraries/`
   and the accepted `eula.txt` from the 1.21.1 test directory. Override
   the latter with `--eula <file>` if needed.
3. Build both jars and run the launcher. Seven small, muted game windows
   can appear. No input, accounts or tokens are needed for the local test.

```powershell
.\gradlew.bat -p modules/neoforge build rideTestJar "-Pneo_profile=1.20.2-1.21.1" --no-daemon --console=plain
python -B modules/neoforge/vanilla_ride_test.py
.\gradlew.bat -p modules/neoforge build rideTestJar "-Pneo_profile=1.21.2-26.4.1" --no-daemon --console=plain
python -B modules/neoforge/vanilla_ride_test.py --game 1.21.2
python -B modules/neoforge/vanilla_ride_test.py --game 1.21.8
python -B modules/neoforge/vanilla_ride_test.py --game 26.3
python -B modules/neoforge/vanilla_ride_test.py --game 26.4
python -B modules/neoforge/vanilla_ride_test.py --game 26.4.1
```

The [launcher](../modules/neoforge/vanilla_ride_test.py) verifies the
Mojang launch metadata, client jar, libraries and asset index.
Loom provides a download cache for 1.21.1. Newer versions use the
original Mojang files from the installed matrix. All seven processes
start the stock main class in separate game directories with no loader.
The offline server binds to `127.0.0.1` on a temporary port and allowlists
only the seven test names and UUIDs. Keep this mode confined to a disposable
local test. Each run leaves logs, a fresh world and the staged jars under
`build/neo1211/ride-*/` for 1.21.1 or `build/neo-matrix/ride-*/` otherwise.
The launcher prints both jar hashes and stops its own processes on exit.

### What the test measures

- The server loads the packaged candidate from `build/<profile>/libs` in the
  NeoForge module. A separate [test mod](../modules/neoforge/src/rideTest)
  from `build/<profile>/probes` needs an explicit JVM flag and a loopback server.
  It waits for seven named connections and places a vanilla boat on water.
- The test supplies the right-click requests to the normal server packet
  handler. It checks reach and leaves the vanilla capacity check in place.
  Never use forced mounting or `/ride` to establish a capacity limit.
- After six board, the seventh must stay on shore. For 100 ticks the
  server checks the passenger order, driver, excluded player and live
  connections. It also checks adjacent server positions are 0.6 blocks
  apart. The driver exits and the seventh retries. The next rider takes
  control and the same checks run for another 100 ticks.
- In 1.21.1, `LocalPlayer.tick` sends player input while riding. In the
  newer clients tested here, input is sent on changes. The riding
  branch sends `ServerboundMovePlayerPacket.Rot` every tick. Check the
  correct packet type while each player is aboard. In both cases require
  at least ten replies per rider and ten vehicle packets from the driver
  in **each** window. See the two `BIGGERBOATS_RIDERS` lines.
- Recheck the bytecode of `LocalPlayer.tick` before adding another game.
  Keep packet construction in the test mod. The 1.21.8 anchor has a
  factory for interactions. The 26.3 and 26.4 packets are records, so the test
  resolves its constructor at runtime. Both call the server handler.

Require exit code zero and `BIGGERBOATS_VANILLA_RIDE_TEST_PASS`. For
failures, check `server/console.log` for the actual mod files, seat limit,
seven joins and the first failed assertion. Check `BoatTestN/console.log`
for the vanilla resource manager and the same loopback port. A missing
cache file should be restored with the focused smoke command. Keep the
hash checks intact.

### Diagnose 26.4 logins

On NeoForge 26.4.0.34-beta an empty allowlist blocked all connections.
The launcher now writes only the seven local test UUIDs and names.
With that setup some clients still disconnected during configuration.
The server logged `Network Protocol Error` and either a duplicate
`neoforge:vanilla_filter` handler or a missing handler in
`NetworkFilters.cleanIfNecessary`. This happened before boarding.

1. Keep the strict test above as the primary result. Save the full
   server log and each client log. Record the player names and the
   number of successful first joins before trying again.
2. For a control, repeat on the same NeoForge pin in a fresh directory.
   Use the same server properties with a fresh loopback port, the same
   allowlist and accepted EULA. Leave `mods/` empty. Launch the same
   seven stock clients two seconds apart. Count joins and configuration
   failures, then stop the server. There is no ride observer in this test.
3. To distinguish login failures from riding behavior, run the following
   optional diagnostic with the candidate and observer restored.

```powershell
python -B modules/neoforge/vanilla_ride_test.py --game 26.4 --diagnose-rejoins
python -B modules/neoforge/vanilla_ride_test.py --game 26.4.1 --diagnose-rejoins
```

Only a pre-join configuration disconnect with the filter error qualifies.
Each retry starts a stock client in a new `retry-*/BoatTestN` directory
using the original identity. A failed ride or disconnect after joining
still fails the test. Exit 2 means the ride succeeded after one or more
failed logins. Require exit 0 without retries for a clean multiplayer pass.
See the [recorded results](smoke-tests.md#vanilla-multiplayer) before
using a newer NeoForge pin.

### Asset revisions and executable changes

Loom and NeoForm cached different revisions of asset index 17 during
testing. Both listed the same client and libraries. `read_manifest` pins
the SHA-256 of the game ID, main class, client download and complete
library list in a fixed JSON encoding. It verifies the asset index ID
separately and checks the cached index against its manifest SHA-1.
Both revisions passed. Altering the main class, game ID, client hash,
library list, index ID or index digest failed the corresponding check.

When adapting this launcher, review those fields against the target
version's official manifest before updating the digest. Also revisit
native-library rules, the local cache layout, protocol packet handlers
and game settings. An asset refresh alone can leave the game code unchanged.

### Original 1.21.1 prototype result on 2026-12-17

Three local runs passed with the same Bigger Boats jar for Minecraft 1.21.1,
NeoForge 21.1.268 and Java 21. The final two runs staggered attempts five
ticks apart. All seven connections stayed live until the server stopped.
The table records the last run.

| 100-tick interval | Riders | Input packets per rider | Driver and vehicle packets | On shore |
| --- | --- | --- | --- | --- |
| Full boat | 1–6 | 100 | Player 1 sent 100 | Player 7 |
| After driver exit | 2–7 | 98–100 | Player 2 sent 100 | Player 1 |

- Prototype SHA-256 `df374e4ed4d59d92b7461c77c2c2bf4e360c8f3bee77002d299a617b675d5504`
- Stock client SHA-1 `30c73b1c5da787909b2f73340419fdf13b9def88`

This establishes synchronized multiplayer riding with vanilla clients.
The observer supplied interactions. Manual mouse input, steering around
obstacles and the appearance of individual seats were outside this test.
Stock clients can still draw overlapping passengers. Installing Bigger
Boats on the client is optional for the visual changes.

## Verify the optional NeoForge client

Run from the repository root in a graphics session.

```powershell
.\gradlew.bat -p modules/neoforge clean build rideTestJar runSmokeClient --no-daemon --console=plain
```

The [ModDevGradle](https://github.com/neoforged/ModDevGradle) run uses
`clientSmoke` as its development source set. Only the [test probe](../modules/neoforge/src/clientSmoke)
loads from loose classes. `stageClientJar` copies the verified prototype
into `modules/neoforge/build/<profile>/smoke-client/mods/`. Keep that directory
disposable. The task replaces its contents and writes test options.

After 120 ticks at the title screen the probe asks NeoForge which file
provided `biggerboats`, checks the path and compares its bytes with the
build output. It looks for the injected stretch handler in the anchor's
`BoatRenderer` or `AbstractBoatRenderer` and exercises the length and
seat calculations through eight passengers.
On success it writes `client-passed.txt` and quits. The task clears stale
markers, times out after three minutes and requires a fresh
`BIGGERBOATS_NEOFORGE_CLIENT_PASS`. Check `build/<profile>/smoke-client/logs/latest.log`
in the module if startup fails.

On 2026-12-17 this passed with the same jar as the multiplayer test.
This check covers client startup and mixin application. A visual review
of occupied boats in a world remains separate.

## Reuse this sequence on another mod

| Question | Evidence to keep with the port |
| --- | --- |
| What must a player still be able to do? | A concrete action, its expected result and an action that must fail. Include a replacement or reconnect if state is shared. |
| Can the client stay vanilla? | List registries, mandatory payloads and client assets. Test a real unmodified client when that is part of the contract. |
| What belongs to each loader? | Trace entry points, lifecycle events, config paths, mappings, metadata and mixin registration. Keep the gameplay decisions in shared code. |
| What actually ran? | Record the game, loader, JDK, jar digest, mod list, positive and negative assertions, and what the test could not observe. |
| Can one jar cover more versions? | Copy that jar unchanged into each exact runtime. Check metadata, method targets, client startup, dedicated startup and gameplay before claiming compatibility. |

### Add the second loader to an existing publisher

1. Keep the original loader's selectors stable. Give the new loader a
   distinct prefix in job names, validation artifacts, receipts and
   recovery filters. Here `neoforge-1.21.2-26.4.1` identifies the workflow
   selection and `1.21.2-26.4.1` identifies the standalone build.
2. Pass the existing release version into the second build. Keep
   [test probes](../modules/neoforge/src/installedTest) outside the jar.
   Produce the store plan only after testing the same file on every pin.
3. In [the publisher](../scripts/publish.py), compare the downloaded
   file, its embedded metadata, the logs, the exact profile and the plan
   before making any upload request. Check all selected files before
   starting the first upload. Never rebuild in the job that holds tokens.
4. Check [Modrinth version metadata](https://docs.modrinth.com/api/operations/createversion/)
   and the [CurseForge upload API](https://support.curseforge.com/support/solutions/articles/9000197321-curseforge-upload-api).
   Send `neoforge` on Modrinth and resolve `NeoForge` in CurseForge's
   current catalog. Audit dependencies from the actual mod. Here the
   NeoForge file has no required external mod.
5. Exercise a mixed selection, a loader-only dry run and a missing-store
   recovery. Check the two plans' SHA-512 values against the archived
   file. Inspect the changelog as well as tags for old installation advice.
   See the [selector table](modrinth-publishing.md#choose-files-for-either-loader)
   and [recovery steps](modrinth-publishing.md#recovery).
