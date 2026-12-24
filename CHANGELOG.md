# Changelog

## Unreleased

- Updated the shared store summary and installation instructions for Forge
  support in 1.3.0. Listed the two unsupported Minecraft versions and
  clarified that only Fabric needs Fabric API.
- Published and [verified both listings](gradle/modrinth-project-pages.md#live-update-record).
  Edited the CurseForge summary in General. Confirmed both descriptions
  and summaries after cached reads cleared without repeating any writes.

## 1.3.0 - 2026-12-24

- Merged [PR #14](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/14) and tagged
  `e680f299d59a4f412d368a72ea3c62f060f861d3` as `v1.3.0` after the
  [guarded publish](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51562415066). Both main runs passed 148 launches.
  All nine Modrinth versions were listed and all nine CurseForge files
  were approved. All 18 downloads matched the validated jars.
  Recorded [file IDs and hashes](gradle/verification/1.3.0-release.json)
  and refreshed the Fabric smoke matrix. Checked both stores read-only.

- Audited the [1.3.0 dry run](gradle/modrinth-publishing.md#130-dry-run).
  All nine jars passed 148 launches. Matched both stores' 18 plans to
  tested bytes and mocked multipart requests. The upload step was skipped.
  Verified the same Forge 1.21.1 jar with seven clients, server restart,
  reconnection, driver handoff and client-side rendering.

- Let push and PR builds select the last enabled Forge range even when
  the render-state range is temporarily disabled for a new game.

- Documented Forge installation, version discovery, tested boundaries,
  installer setup, checks, multiplayer scope and next-game procedure.
  Included review-only store wording without changing the active fields.

- Enabled three Forge profiles for 1.3.0 after the complete candidate
  audit. Added shared player notes and a representative Forge release
  check to the Fabric and NeoForge push and PR workflow.

- Recorded all Forge candidate pins, jar and probe SHA-256 values,
  per-side log digests and two multiplayer rides after downloading the
  successful GitHub artifacts and verifying all three packages.

- Allow the standalone seven-client job to verify release bytes as well
  as candidates. It has no publishing steps or store credentials.

- Added read-only Mojang, Forge Maven and Modrinth discovery for the next
  stable version and confirmed the multiplayer candidate on Forge 52.1.22.

- Added guarded Forge validation, loader-specific catalog resolution,
  filenames, player notes and both-store plan checks. Covered missing
  evidence, metadata mutations, recovery and exact mocked upload bytes.

- Shared the server interaction, overflow, driver and packet checks
  across the Forge and NeoForge multiplayer test mods. Added a separate
  Forge job to restart a real server, reconnect the test players and
  measure six-seat spacing and model scale on one enhanced client.

- Added Forge selection to the manual candidate workflow and a fast
  representative build. Keep complete evidence separate from partial
  checks and validate exact games, loader markers, hashes and commits.

- Grouped Forge by the SRG boundary and the change to AbstractBoat.
  A metadata-only widening failed on 1.20.6 for `m_213801_` and on
  1.21.3 for `Boat.getMaxPassengers`. Shared the render-state capacity
  code and selected exactly one render or submit hook without MixinExtras.
  Verified both modern mixin registrations after a failed 1.21.8 third
  boarding attempt. Isolated legacy remapping and test-only watcher cleanup.

- Added the isolated Forge 1.21.1 pilot with the shared direct boat mixins,
  configuration and tests. Shared installer and launcher code keeps separate
  Forge installations, pinned client and server launch arguments and probes.
  The pilot is unpublished and excluded from release planning.

- Recorded the pre-Forge baseline on Gradle 9.8.0 with Java 17, 21 and 25.
  Preserved the six existing profiles and independent listing workflow.

- Merged [PR #13](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/13) and verified both
  [read-only workflow runs](gradle/modrinth-project-pages.md#live-update-record)
  on `main`. The CurseForge-only run skipped Modrinth. Both listings matched.
- Added a separate manual [listing workflow](.github/workflows/sync-store-pages.yml)
  and [operator guide](gradle/modrinth-project-pages.md#sync-the-listings).
  Checks run by default. Writes require a fresh dispatch on current `main`.
  The public copy and jar release workflow are unchanged.
- Added Python listing checks for Modrinth and CurseForge using the existing
  shared Markdown. The commands verify project identity before changes and
  read the result back. CurseForge's short summary is check-only.
  Added offline tests for field selection, formatting, credentials and
  failed or unverified requests.

## 1.2.1 - 2026-12-18

- Merged [PR #12](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/12) and tagged
  `69ce12457ce3991bc928c682965cb38090e4957f` as `v1.2.1` after the
  [publish run 50204753150](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204753150). The two extended ranges passed 24 client and 24 dedicated-server
  checks in both the rehearsal and the release. All four public downloads
  matched the tested files. Updated both project descriptions and recorded
  the [store IDs and checksums](gradle/modrinth-publishing.md#publish-history).

- Prepared 1.2.1 for Minecraft 26.4.1. The 1.2.0 jars list exact games,
  so both modern profiles need updated metadata. Reused both compile
  anchors and all existing gameplay and rendering code.
- Made adjacent NeoForge ranges disjoint when a loader line starts at
  build zero. Verified the generated ranges with the installed Maven
  parser and tracked expanded TOML inputs for incremental builds.
- Added the 26.4.1 Fabric runtime, NeoForge pin, launch checks and
  stock client test inputs. Allowed time for the server to finish its
  initial chunk saves before starting clients. Updated profile selectors,
  publishing tests, download guidance and project copy.

## 1.2.0 - 2026-12-18

- Merged [PR #11](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/11) for #7. Published four Fabric and two NeoForge jars from
  `88de0de1bfa48420fe2fff36f63a4bd5c081e5a8` in [run 50195356853](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50195356853).
  Tagged that commit as `v1.2.0`. Both the dry run and the live run
  passed 48 client and 48 dedicated-server checks. All 12 public
  downloads matched their tested SHA-512 hashes. See the
  [store IDs and checksums](gradle/modrinth-publishing.md#publish-history).
  Both Modrinth and CurseForge now use the shared summary and description.

- Prepared 1.2.0 for #7. Both loaders use the same mod version and
  release notes. Documented the six download ranges, optional client
  install and Fabric API requirement in the README and store copy.
  Kept loader diagnostics in the engineering records.

- Verified both NeoForge profiles on GitHub Actions for #7. Dry run
  [50186384159](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50186384159)
  passed 46 launches. Checked the downloaded jars and both stores'
  plans against the live CurseForge IDs and local hashes. No uploads.

- Documented how to add the second loader to a guarded publishing
  workflow, including profile filters, test scope and dependency checks.
  Verified the live CurseForge catalog for both NeoForge ranges and
  compared the combined plans to the successful 1.1.1 Fabric records.

- Wired the two NeoForge profiles into the guarded Modrinth and CurseForge
  workflow for #7. Verify both kinds of TOML, per-game reports and exact jar
  hashes. Resolve the selected loaders and keep Fabric API on Fabric only.
  Added tests for mixed selections, upload metadata, integrity and recovery.
  Separate NeoForge notes preserve the published Fabric 1.1.1 changelog.

- Added a release mode to the installed NeoForge tests for #7. Check
  the release file, probe and all staged copies. Export logs and a
  complete report only after both sides pass on each pinned game.
  Added offline tests for partial runs, stale results and changed bytes.

- Added both NeoForge profiles to the fast Actions build for #7. An
  explicit release flag selects the shared mod version and isolated
  output folders. Candidate builds and test mods stay out of the
  six-jar build artifact.

- Extended the seven-client test to the second NeoForge jar. Pinned stock
  client launch inputs, counted the rotation packets newer riders send
  and verified driver transfer on 1.21.1, 1.21.2, 1.21.8 and 26.3.
  Reproduced intermittent 26.4.0.34-beta
  login failures on a separate server with no mods. Kept a ride that
  requires reconnecting distinct from a clean multiplayer pass (#7).

- Covered NeoForge 1.21.2 through 26.4 with a single 1.21.8 build for
  #7. Select the installed AbstractBoat package, preserve vanilla riding
  height and handle the three renderer signatures in one mixin. Verified
  the two candidates on 23 installed clients and 23 dedicated servers.
  Documented the failed 1.21.2 boundary check and the nine beta pins.

- Added installer-based NeoForge smoke tests with a separate test mod
  and the same survival-player fixtures as Fabric. Included the legacy
  pack metadata needed by 1.20.2 and 1.20.3, declared the minimum Mixin
  version and passed every installed client and server through 1.21.1.

- Added separate NeoForge anchor and runtime profiles for #7. Generate
  both loader metadata formats where needed, compile the 1.21.1 anchor
  to Java 17 bytecode and isolate each profile's outputs. The first
  candidate passed the seven-client ride test again.

- Made the seven-client launcher tolerate Mojang asset index revisions
  while pinning the executable inputs. Verified both cached manifests and
  rejection of altered launch data (#7).

- Added a NeoForge 1.21.1 client smoke task for #7. It verifies the
  staged jar path and bytes, the renderer mixin and geometry through
  eight riders. Documented the checks to carry over to other mods.

- Verified six simultaneous vanilla riders on a NeoForge 1.21.1 server
  with a seventh client attempting to board (#7). Added a separate local
  observer and a launcher that checks the stock client's files. Recorded
  packet counts, seat spacing, overflow rejection and driver handoff in
  the [porting guide](gradle/neoforge-porting.md).

- Added an isolated ModDevGradle build for Minecraft 1.21.1 on NeoForge
  21.1.268 (#7). Reused the capacity and renderer mixins, checked the
  packaged jar and tested dedicated-server startup and configuration
  reload. This prototype is outside the publishing workflow.

- Isolated the loader-independent server startup, configuration and
  geometry for #7. Fabric delegates from its own initializer. Added a test
  for reloading the shared config path on successive server starts.

## 1.1.1 - 2026-12-16

- Released four Fabric jars for 25 stable versions from PR #9. Tagged
  `3b8a4043461c209d803158c71948b73c6f6d2aa2` as `v1.1.1`. All 25 clients
  and dedicated servers passed. The [release history](gradle/modrinth-publishing.md#publish-history)
  records the upload runs, file IDs and SHA-512 checksums. Downloaded
  all four published pairs and verified identical bytes across the stores.
- Combined all six stable 26.x releases in a single 26.1.2 build. Generated
  exact Fabric alternatives from the tested game labels and checked the
  packaged metadata. Retired the separate snapshot jar.
- Added CurseForge to the manual GitHub Actions workflow. Validated
  profiles in parallel, checked all jar hashes before uploading and saved
  completed file IDs. Excluded duplicate version categories 1 and 615
  when resolving the CurseForge catalog.
- Corrected the CurseForge relation ID to a JSON integer in PR #10 after
  the upload API rejected a string. Added regression tests for the actual
  multipart body and a recovery option that checks successful source jobs
  and public Modrinth hashes before sending the same jars to CurseForge.

## 1.1.0 - 2026-12-16

- Merged #8 and closed #6. Published eight Fabric jars from
  `4e0ae4f8bc4a45d324105c8b2075faf6ae22692d` and tagged the same
  commit as `v1.1.0`. Verified the public files, game version labels,
  Fabric API dependencies, release notes and Modrinth page copy.
- All 26 client and dedicated-server pairs passed the dry runs and the
  real publishing workflows. [Release records](gradle/modrinth-publishing.md#publish-history)
  link each upload to its validation run. A separate connected client
  test on 26.4 verified steering at limits 3, 4 and 6.

- Add server-configurable boat capacity for 1.1.0 (#6). Load
  `config/bigger-boats.properties` on server start, validate `maxPassengers`
  from 1 to 8 and fall back to 4 without overwriting invalid files.
- Use the live rider count for seat offsets and optional rendering above
  four riders. Let vanilla position one and two riders. Cover parsing,
  fallback and geometry with tests and remove fixed limits from smoke checks.
- Test configured capacity with temporary survival players on packaged
  dedicated servers. Verify normal boarding, driver handoff, overflow
  rejection, seat positions and remounts. Give each selected capacity its
  own smoke directory and log and bind local test servers to loopback.

- Correct the pre-26 profiles after the earlier launch-only checks missed
  absent mixin targets on 1.20.5 through 1.21.1. Group jars by the actual
  boat and renderer APIs, keep vanilla height and rotation through 1.21.1,
  and match the render-state API on 1.21.2 through 1.21.8.
- Require the boarding and driver checks on every advertised runtime and
  fail on missing Bigger Boats mixin targets in either launcher.

- Replace redundant version and download footers in Modrinth descriptions with a GitHub issue link for missing versions and feature requests.

- Clarify Bigger Boats’s public feature summary and installation details in the canonical Modrinth copy and README.

- Record the shipped plain-type icon assets as the source for Modrinth project icons. Existing mod files and galleries are unchanged.

- Replace project and embedded icons with deterministic plain typography.

## 1.0.2 - 2026-12-11

- Promoted stable 26.3 and 26.4 after packaged client and server checks
  in run `48721567702`. Published both versions in run `48728615671`.
- Stabilized hosted client smoke launches with SDL3 EGL, Mesa software
  graphics, a longer live tick window and bounded task execution.
- Added dedicated-server checks for natural boarding, the four-rider
  limit, fifth rider rejection, separated seats, dismount and replacement.

## 1.0.1 - 2026-06-24

- Added stable Minecraft `26.2` and `26.3-snapshot-1` support profiles while
  keeping the existing `26.x` source compatibility overlay.
- Split the old prerelease-era `26.1-26.2-pre-3` release lane into
  `26.1-26.1.2`, `26.2`, and `26.3-snapshot-1` publish profiles to match
  Fabric API's current per-minor Minecraft dependency predicates.
- Updated the 26.x build lane to Fabric Loader `0.19.3`, Loom `1.17-SNAPSHOT`,
  Fabric API `0.153.0+26.2` for stable `26.2`, and Fabric API `0.153.1+26.3`
  for `26.3-snapshot-1`.
- Updated the Gradle wrapper to `9.5.1` for the current Fabric 26.2 toolchain.
- Verified `1.0.1` locally with `buildAllVersions` plus targeted client and
  dedicated-server smoke for `26.2` and `26.3-snapshot-1`.
- Published `1.0.1` through guarded GitHub Actions run `28088910843` attempt 2
  after the full client and dedicated-server smoke matrix passed.

## 1.0.0 - 2026-06-13

- Scaffolded Bigger Boats from the Lifetime Stat Tracker multi-version Fabric
  pipeline, including Gradle profiles, GitHub Actions build/smoke workflows,
  smoke launcher module, release-jar metadata checks, and guarded Modrinth
  publishing tasks.
- Kept `AGENTS.md` copied word-for-word from the donor repo as requested.
- Added server-authoritative vanilla boat capacity mixins for four passengers.
- Added optional client-side seat positioning and dynamic boat model length
  scaling for three- and four-passenger boats.
- Added client and dedicated-server smoke-test entrypoints with
  `BIGGERBOATS_SMOKE_TEST_PASS` and `BIGGERBOATS_SERVER_SMOKE_TEST_PASS`
  markers.
- Replaced the copied Lifetime Stat Tracker Modrinth project id with Bigger
  Boats project id `AqXkZezn`.
- Replaced the generated placeholder icon with the supplied `bigger-boats.jpg`
  as the packaged mod icon.
- Updated the live Modrinth project page copy, license, and icon.
- Recorded local 1.21.11 dedicated-server smoke evidence proving the server
  sees `maxPassengers=4`.
- Published release jars for all supported compatibility profiles after the
  GitHub publish gate passed client and dedicated-server smoke across the full
  supported matrix.

## Research Notes

- Server-side capacity is viable because vanilla passenger lists are generic
  entity state. The server can accept and sync more passengers than vanilla
  boats normally allow.
- A fully unmodded client cannot be forced by the server to render a longer boat
  model or use custom seat offsets. The optional client install handles that
  visual layer.
- Boat implementation classes split across the supported range:
  `net.minecraft.world.entity.vehicle.Boat` in `1.20.x`,
  `net.minecraft.world.entity.vehicle.AbstractBoat` through `1.21.10`, and
  `net.minecraft.world.entity.vehicle.boat.AbstractBoat` in `1.21.11+`.
- The Modrinth project now reads back as `project_type=mod`,
  `client_side=optional`, and `server_side=required`.
