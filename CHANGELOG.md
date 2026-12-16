# Changelog
## Unreleased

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

- Stable Minecraft 26.3 and 26.4 passed exact packaged client and dedicated-server validation on 2026-12-11. Promoted 26.3,26.4 to supported release profiles for 1.0.2; scoped publish validation and upload remain pending. Evidence: 26.3: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702; 26.4: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702.

- Stabilize hosted client smoke launches with SDL3 EGL, Mesa software
  graphics, a longer live tick window, and bounded task execution.

- Staged stable Minecraft `26.3` and `26.4` candidate profiles with Fabric Loader
  `0.20.1`, Loom `1.19.7`, and Gradle `9.8.0`; promotion awaits verification.
- Added a real server-side functional smoke assertion for stable 26.3 and
  26.4: natural boarding, four-rider capacity, fifth rejection, separated
  positions, dismount, and replacement. Both versions passed a local Fabric
  diagnostic launch; official packaged and client validation remains pending.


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
