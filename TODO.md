# TODO

## Current checkpoint

- [Fast build 51547571181](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51547571181)
  passed on the rehearsal commit. When the latest range is a candidate,
  use the last enabled Forge range in the fast build. All 50 tests and
  actionlint passed. An in-memory check of the three local jars rejected
  all 38 altered packages, including changed loader, version, game list,
  side, licenses, mixins and test classes. Await the remaining hosted jobs.

- All nine 1.3.0 jars built locally, including both NeoForge test mods and
  the Fabric smoke matrix check. An extra Windows launch pair on 26.4.1
  with Forge 68.0.2 passed. See the [Forge guide](gradle/forge-porting.md)
  for exact commands, boundaries and beta channels. Parsed eight PowerShell
  blocks, checked local links, ran 50 offline tests and confirmed both store
  listings still match. Proposed copy is outside the parsed fields. Await
  the full rehearsal and retry transient dependency download failures only.

- Prepared 1.3.0 for rehearsal with all three audited Forge groups.
  The nine selectors cover 26 Fabric, 24 NeoForge and 24 Forge games.
  Verified all three local Forge release jars, 50 offline tests and
  actionlint. The fast workflow builds one representative Forge release.
  Next check all nine rebuilt files in the guarded dry run and compare
  multiplayer and release SHA-256. No release or listing write requested.

- Audited the [Forge candidates](gradle/verification/forge-candidates.json)
  at `e598f46` from [run 51545106578](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51545106578).
  All 48 checks passed, with 10, 6 and 32 launches across the three groups.
  Verified every console log hash, side, marker, runtime, jar, probe and
  commit. Local and hosted jar hashes match for all three. Next enable
  the tested profiles and rebuild all loaders as 1.3.0 for rehearsal.

- Added a separate `forge_ride_release=true` run to compare the multiplayer
  jar with a guarded rehearsal. Confirmed Gradle rejects release builds for
  a disabled range, 49 tests and actionlint passed. The original
  `forge_ride=true` still selects the unpublished candidate.

- The [1.21.1 rides](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51545731170)
  passed with seven stock clients and then six plus one Forge client
  reconnecting. Both showed six seats, blocked overflow and driver handoff.
  Verified client spacing 0.6, scale 2 and the same candidate SHA-256 as
  the six installed launches for this range. Rechecked all 26 stable games
  with `python -B scripts/forge.py --versions`. 68.0.2 now exists, keep
  the tested 68.0.1 pin for 26.4.1. All 49 offline tests passed.

- Integrated both stores' Forge release plans and existing recovery path.
  Native plans recheck the downloaded bytes. Forge also binds each log and
  pin to the source commit. All 48 offline checks and actionlint passed.
  No Forge selector is live yet. Audit installed candidates before promotion.

- With only Bigger Boats on Forge 52.1.22, a fresh 1.21.1 server
  generated four seats and reloaded six on restart. Both NeoForge
  observers and the Forge observer compiled. All 44 offline tests and
  actionlint passed. Run the two seven-client checks on a hosted display.

- Installed Forge candidate jobs now export each tested jar, both sides'
  logs, the commit, pins and hashes. All 44 offline checks and actionlint
  passed. The local 59.0.5 server exited cleanly with test-only Forge
  config cleanup. Audit all three ranges before promotion.

- Pinned three Forge candidates for 24 stable games. The Mojang and
  Modrinth catalogs list 26 releases through 26.4.1. Forge Maven has
  no stable game build for 1.20.5 or 1.21.2. Verified installer checksums
  and 9,805 shared files. Local package checks and shared tests passed.
  Windows spot checks covered 1.20, 1.20.4, 1.20.6, 1.21, 1.21.1,
  1.21.3, 1.21.8, 1.21.9 and 26.4.1. Local parallel launches exhausted
  Windows commit capacity. Keep local games sequential and use hosted
  jobs for full evidence. Next run the installed candidate matrix.

- Forge 52.1.22 pilot passed on installed Minecraft 1.21.1, JDK 21,
  with candidate SHA-256 `460365e9c76079104721a2c27f579ed9a5c3684971cfed37a39887323f028865`.
  The client found the BoatRenderer injection and checked geometry through
  eight. The dedicated server verified six seats, overflow, spacing, driver
  and remount. Verified native metadata, Java 17 classes, icon and licenses.
  All 41 offline tests and the 1.21.2 NeoForge client/server rerun passed.
  Next probe SRG and official-name ranges and test stock clients.

- Started the Forge port from clean [main a386b2a](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50608532648).
  On 2026-12-24 all 41 offline tests, Fabric buildAllVersions and
  verifySmokeTestMatrix, and both NeoForge build and installedTestJar
  release builds passed. Both read-only listing checks matched.
- Pilot a separate 1.21.1 candidate with the shared config, vanilla boat
  mixins and six-rider assertions. Prove optional client use and test
  each exact runtime before enabling any new store selectors.

- Merged [PR #13](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/13) as `f836690` on 2026-12-20.
  Both [read-only checks on main](gradle/modrinth-project-pages.md#live-update-record)
  passed. Modrinth and CFWidget matched the public copy. GitHub explicitly
  skipped the Modrinth step when only CurseForge was selected.
- The [manual listing workflow](.github/workflows/sync-store-pages.yml)
  passed actionlint and local dispatch guard checks. All 41 offline tests
  passed. Direct Core API reads and writes to either store used mocks only.
- No listing edits are pending. For a future requested change, follow the
  [listing guide](gradle/modrinth-project-pages.md#sync-the-listings), run a
  read-only check first and verify the selected stores after the edit.

## Released 1.2.1

- Released 1.2.1 for Minecraft 26.4.1 on Fabric and NeoForge on 2026-12-18.
  [PR #12](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/12) extended both ranges without changing gameplay or compile anchors.
  The annotated tag and [GitHub Release v1.2.1](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.2.1) point to
  `69ce12457ce3991bc928c682965cb38090e4957f`.
- The [dry run](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50201511207) and
  [publish run 50204753150](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204753150) each passed 48 checks across seven Fabric and 17 NeoForge
  client/server pairs. The separate [seven-client diagnostic](gradle/smoke-tests.md#vanilla-multiplayer)
  verified the six-rider sequence after one pre-join reconnect.
- Both Modrinth versions are listed and both CurseForge files are approved.
  Verified the [four downloads](gradle/modrinth-publishing.md#publish-history)
  and both public descriptions. The other four ranges stay on 1.2.0.
- For the next patch, check the exact game allowlists and NeoForge version
  boundaries, then test the extended jars across their full ranges.

## Released 1.2.0

- Released 1.2.0 for Fabric and NeoForge on 2026-12-18. [PR #11](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/11)
  closed [issue #7](https://github.com/ThatMasonGuy/minecraft-bigger-boats/issues/7). The annotated tag and
  [GitHub Release v1.2.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.2.0) point to `88de0de1bfa48420fe2fff36f63a4bd5c081e5a8`.
- All six jars passed 96 installed checks in both the rehearsal and the
  [publish run](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50195356853). Verified the
  [store files and checksums](gradle/modrinth-publishing.md#publish-history)
  for all six pairs. Both Modrinth and CurseForge now use the shared summary and description.
- For the next game release, test the existing jars with the new runtime
  before creating another compatibility range.

## NeoForge implementation

- Issue #7 now builds four Fabric and two [NeoForge profiles](modules/neoforge/profiles.json)
  on push and pull request. NeoForge release builds use the shared version
  and separate output folders. Local development still defaults to candidate
  builds. The release launcher now exports per-game logs and a complete
  client/server report for each exact jar. All 46 installed checks passed
  with the release filenames and embedded version. The combined offline
  rehearsal produced 12 plans with unchanged Fabric payloads.
- The guarded workflow now selects both loaders, with loader-specific
  dependencies and recovery. The [hosted NeoForge rehearsal](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50186384159)
  on `ec7c24b` passed all 23 installed client/server pairs and generated
  [four verified store plans](gradle/modrinth-publishing.md#neoforge-dry-run).
  That rehearsal made no uploads. The earlier 1.1.1 release was Fabric-only.
- Candidate testing established the two NeoForge ranges.
  The same Java 17 jar passed all seven installed clients and servers
  from 1.20.2 through 1.21.1. One Java 21 jar passed all sixteen pairs
  from 1.21.2 through 26.4. The old jar failed the 1.21.2 capacity hook.
  See the [checks and hashes](gradle/smoke-tests.md#neoforge-candidates).
- Both anchors passed the shared tests and packaged client probe.
  All four Fabric builds and the focused 1.21.1 client and six-rider
  server checks passed.
- Seven stock clients completed the six-rider test on 1.21.1, 1.21.2,
  1.21.8 and 26.3. On 26.4.0.34-beta the same test completed only after
  one reconnect. Login failures also occurred with an empty mods folder.
  See the [multiplayer results](gradle/smoke-tests.md#vanilla-multiplayer).

## Original 1.21.1 prototype

- Issue #7 starts with a local NeoForge 1.21.1 prototype. The standalone
  build uses the shared server configuration, geometry and 1.20–1.21.1
  mixins. The installed NeoForge 21.1.268 server generated the four-seat
  default and reloaded six on restart with only the prototype jar.
  Three local seven-client tests passed. Six stock clients rode together,
  the seventh was blocked, and a seat opened when the driver exited.
  The optional client loaded that packaged jar and verified the renderer
  and geometry through eight riders. This first experiment covered 1.21.1.
  The launcher accepts both observed asset index revisions while
  checking the client and library hashes.
- All four Fabric builds and the 1.21.1 packaged client and six-rider
  server checks passed locally on 2026-12-17 after the extraction.

## Released 1.1.1

- Released Bigger Boats 1.1.1 on 2026-12-16. The annotated `v1.1.1` tag
  and [GitHub Release](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.1.1)
  point to `3b8a4043461c209d803158c71948b73c6f6d2aa2` from PR #9.
- Four Fabric jars cover 25 stable Minecraft versions. The 26.1.2 build
  passed all six stable 26.x versions. 26.3 Snapshot 1 remains on 1.1.0.
- Every client checked seat positions through eight riders. Each dedicated
  server checked boarding, overflow, control transfer and remount at four.
- Both stores list all four jars. Verified the public downloads byte for byte
  after PR #10 fixed the numeric Fabric API dependency ID. The
  [release records](gradle/modrinth-publishing.md#publish-history) link
  each upload and document how to recover a partial release.

## Released 1.1.0

- Released Bigger Boats 1.1.0 for Fabric on 2026-12-16. PR #8 closed #6.
  The annotated `v1.1.0` tag and [GitHub Release v1.1.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.1.0)
  point to `4e0ae4f8bc4a45d324105c8b2075faf6ae22692d`.
- The guarded dry runs and publish runs passed all 26 client launches and
  26 dedicated-server checks. All eight listed files were downloaded and
  verified. [Publish records](gradle/modrinth-publishing.md#publish-history)
  link the run IDs to each Modrinth version.
- Synced and verified the Modrinth project copy. The server is required
  and client installation remains optional.

## Configurable passenger limit for 1.1.0

- Issue #6 adds `config/bigger-boats.properties` on dedicated and integrated
  server startup. `maxPassengers` accepts 1 through 8 and defaults to 4.
  Missing or invalid values fall back to 4 without replacing existing files.
- All four boat overlays read the server limit. Positions and optional client
  rendering follow the live rider count, including five through eight seats.
- Added config and geometry tests and made smoke checks capacity-aware.
- Local `buildAllVersions` passed on 2026-12-16 for all eight profiles,
  including 14 JUnit cases per profile and release metadata verification.
- The previous publish log (run `48685423914`) showed missing boat and
  renderer targets on 1.20.5 through 1.21.1. Regrouped the 1.x jars at
  the 1.21.2 and 1.21.9 API changes without adding artifacts or dropping
  supported game versions. All exact server runs now exercise real boats
  with temporary players. Both launchers reject missing mod mixin targets.
- Selected runs can stage a separate config with
  `-Pbiggerboats_smoke_max_passengers=6`. The regrouped jars passed
  six-player checks on 1.20, 1.21.1, 1.21.2, 1.21.8 and 1.21.10.
- Local 26.4 server checks passed at 1, 3, 4 (generated default), 6 and 8
  riders, including driver handoff and remount. An invalid file was left
  intact with a warning and a four-rider fallback. The optional 26.4 client
  passed its launch and geometry checks without creating a config.
- A connected 26.4 test verified movement and steering at three, four
  and six seats. Six worked both with and without the client mod.
  See [local evidence](gradle/smoke-tests.md#local-evidence).

## Earlier checkpoints

- Stable 26.3 and 26.4 passed candidate validation in run `48721567702`
  and shipped as 1.0.2 in run `48728615671`. The smoke launcher uses
  SDL3 EGL, Mesa software rendering and a bounded client tick window.
- Keep project copy in `gradle/modrinth-project-pages.md`. Use the
  existing compatibility list and Versions tab. The shipped plain-type
  icon is the source for the Modrinth project icon.
- `v1.0.1` was published from commit
  `fe4617029325685b16b2d83ca85fd6100a52a9ed`.
- GitHub Release `v1.0.1` is live.
- GitHub Actions run `28088910843` attempt 2 completed the real Modrinth
  publish gate after attempt 1 hit a transient `1.20.2` client smoke download
  setup failure.
- GitHub Actions run `28088906432` completed the normal build gate for the
  `1.0.1` publish commit.
- `1.0.1` adds stable Minecraft `26.2` and `26.3-snapshot-1` support.
- The old `26.1-26.2-pre-3` prerelease-era publish lane has been replaced for
  active builds with `26.1-26.1.2`, `26.2`, and `26.3-snapshot-1`, all mapped
  to the existing `26.x` source compatibility overlay.
- The 26.x lane now targets Fabric Loader `0.19.3`, Loom `1.17-SNAPSHOT`, and
  Gradle `9.5.1`.
- Local `buildAllVersions` passed for `1.0.1` across all supported profiles.
- Local targeted client and dedicated-server smoke passed for `26.2` and
  `26.3-snapshot-1`, with both smoke markers and `maxPassengers=4`.
- `v1.0.0` was published from commit
  `61113dbe297c96f7b132dfd1ce77d010dc519b7f`.
- GitHub Release `v1.0.0` is live with one jar per compatibility profile.
- GitHub Actions run `27429801346` completed the real Modrinth publish gate.
- GitHub Actions run `27429795249` completed the normal build gate after a
  transient download failure was rerun.
- Bigger Boats has been scaffolded from the Lifetime Stat Tracker build,
  workflow, smoke, and publishing pipeline.
- `AGENTS.md` is copied word-for-word from the donor repo.
- The repo started empty and was not a git repository at scaffold time.
- The first implementation is code-complete enough to compile-test:
  - common Fabric initializer
  - client initializer
  - server and client smoke hooks
  - common boat capacity mixin
  - optional client renderer stretch mixin
  - version-profile-specific boat package overlays
- Default-profile `build`, default-profile `buildRelease`, and
  `buildAllVersions` have passed locally.
- Focused 1.21.11 dedicated-server smoke passed locally with
  `BIGGERBOATS_SERVER_SMOKE_TEST_PASS` and `maxPassengers=4`.
- The real publish workflow passed client and dedicated-server smoke for all
  supported profiles/game versions.
- The supplied `bigger-boats.jpg` is packaged as the Fabric mod icon.

## Research Conclusions

- Server-only support can make four riders function for unmodded clients by
  changing vanilla boat capacity on the server.
- Server-only support cannot make unmodded clients render the stretched boat or
  polished four-seat layout. Those are client-rendering concerns.
- Optional client install should improve visuals only; it must not be required
  for joining a Bigger Boats server.

## Next Verification

1. Keep future smoke evidence tied to GitHub run ids in `gradle/smoke-tests.json`
   before making the historical smoke matrix publish-blocking.
2. For the next Minecraft snapshot/release, start by probing whether the shared
   `26.x` overlay still compiles before adding a new source shim.

## Release Prep

- Modrinth project id `AqXkZezn` is recorded in `gradle.properties`.
- The live Modrinth page copy, license, and icon were updated on 2026-06-13.
- Modrinth reads back `project_type=mod`, `client_side=optional`, and
  `server_side=required`.
- See [publish history](gradle/modrinth-publishing.md#publish-history) for
  current version IDs and workflow runs. Earlier Modrinth versions include
  - `1.0.0+mc1.20-1.20.4`: `7VszMwsz`
  - `1.0.0+mc1.20.5-1.21.10`: `Wn7e3XTl`
  - `1.0.0+mc1.21.11`: `sb9snz5O`
  - `1.0.0+mc26.1-26.2-pre-3`: `7SOT3TOv`
  - `1.0.1+mc1.20-1.20.4`: `aTLCkiqE`
  - `1.0.1+mc1.20.5-1.21.10`: `C13qBFnM`
  - `1.0.1+mc1.21.11`: `638gxoL5`
  - `1.0.1+mc26.1-26.1.2`: `ViIEU5Hi`
  - `1.0.1+mc26.2`: `7jcZxjqL`
  - `1.0.1+mc26.3-snapshot-1`: `gNaGk4dn`
- Both stores use the [1.2.1 release notes](gradle/release-notes/1.2.1.md) for the two updated jars.
- Keep the previous `1.0.0` release notes in `gradle/release-notes/1.0.0.md`.
- Keep public project-page copy in `gradle/modrinth-project-pages.md`.
- After a successful real publish, tag the exact publish workflow commit.
