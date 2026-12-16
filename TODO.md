# TODO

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
  six-player checks on 1.20, 1.21.8 and 1.21.10.
- Local 26.4 server checks passed at 1, 3, 4 (generated default), 6 and 8
  riders, including driver handoff and remount. An invalid file was left
  intact with a warning and a four-rider fallback. The optional 26.4 client
  passed its launch and geometry checks without creating a config.
- Next, validate all 26 exact versions in the guarded workflow for PR #8.
  Publish 1.1.0, tag the published commit, create the GitHub Release and
  sync the Modrinth page. Check steering input and seat appearance with
  connected players separately. NeoForge remains under issue #7.

Modrinth listing copy: use the page’s existing compatibility list and Versions tab instead of duplicating them. The description links to GitHub for version requests and feature suggestions.

- Listing refresh: updated the canonical Modrinth copy and aligned the README lead. Sync the summary and description from `gradle/modrinth-project-pages.md`; verify both fields against the API after writing. No release or version metadata change.

Icon checkpoint (2026-12-16): Record the shipped plain-type icon assets as the source for Modrinth project icons. Existing mod files and galleries are unchanged.

Stable Minecraft 26.3 and 26.4 passed exact packaged client and dedicated-server validation on 2026-12-11. Promoted 26.3,26.4 to supported release profiles for 1.0.2; scoped publish validation and upload remain pending. Evidence: 26.3: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702; 26.4: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702.

Hosted validation checkpoint (2026-12-11): prior packaged build completed,
but the first virtual-display client launch stalled until the workflow timeout.
Use SDL3 EGL, Mesa software rendering and a time-bounded smoke task with
a longer client tick window; verify exact candidates and both clean exits.

## Current Checkpoint
- Stable `26.3` and `26.4` profiles are candidates pending build, packaged
  client and dedicated-server validation.
- Cloud diagnostics on 2026-12-11 compiled all candidate Java sources for
  both stable versions with JDK 25 and the exact official APIs. Separate
  test-only jars ran the real dedicated-server functional mount, capacity,
  seating, dismount and replacement checks successfully on both versions.
  Official Gradle packaging and graphical client checks remain pending due to
  cloud sandbox platform limitations. Keep candidate profiles unpromoted.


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
- Published Modrinth versions:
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
- Keep active release notes in `gradle/release-notes/1.1.0.md`.
- Keep the previous `1.0.0` release notes in `gradle/release-notes/1.0.0.md`.
- Keep public project-page copy in `gradle/modrinth-project-pages.md`.
- After a successful real publish, tag the exact publish workflow commit.
