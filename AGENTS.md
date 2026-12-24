# AGENTS.md

## Fresh Agent Start Here

Read these files before making changes:

1. `AGENTS.md` for workflow rules and verification expectations.
2. `TODO.md` for the current checkpoint, confirmed behavior, and migration plan.
3. `README.md` for the user-facing mod shape and command reference.
4. `COMPATIBILITY.md` for the current supported target, drift points, and
   source compat groups.
5. `gradle/version-profiles/README.md` for the active multi-version profile
   model, Java toolchains, compat overlays, and candidate-vs-supported rules.
6. `gradle/smoke-tests.md` for the planned local and CI smoke-test gates.
7. `gradle/modrinth-publishing.md` for Modrinth and CurseForge release notes,
   secrets, dry runs and guarded publishing.
8. [Store listings](gradle/modrinth-project-pages.md) for the shared
   Modrinth and CurseForge summary and description.
9. `gradle/compatibility-release-playbook.md` for the portable strategy borrowed
   from Inventory Sort and adapted to this simpler single-mod repo.
10. [NeoForge porting guide](gradle/neoforge-porting.md) for the candidate
    and release builds, installed matrix and reusable multiplayer test.
11. [Forge porting guide](gradle/forge-porting.md) for Forge mappings,
    exact pins, installed tests, multiplayer evidence and next-version steps.

After reading the docs, run `git status --short` before editing. Preserve any
unrelated user changes.

## Project Workflow

- Keep focused checkpoints across four Fabric, two NeoForge and three Forge profiles.
- After each major change or implementation step:
  1. Update `TODO.md` with completed work, current state, and next relevant task.
  2. Update `CHANGELOG.md` with repo-facing engineering history.
  3. Update `gradle/release-notes/<mod_version>.md` only when the change is
     user-facing for the release being prepared. Do not put internal-only CI,
     shim, refactor, or docs housekeeping into public release notes.
  4. Run the appropriate verification command.
  5. Commit the change before starting the next major step.
- Current verification ladder:
  - Docs-only changes: `git diff --check`.
  - Current single-target build:
    `.\gradlew.bat build --no-daemon --console=plain`.
  - After profile tasks exist, normal local/push sanity check:
    `.\gradlew.bat buildAllVersions --no-daemon --console=plain` or the
    narrower default-profile task documented by the implementation.
  - Targeted Minecraft profile build:
    `.\gradlew.bat build "-Pminecraft_version_profile=<profile>" --no-daemon --console=plain`.
  - Full release validation after smoke tasks exist:
    `.\gradlew.bat ciValidation --no-daemon --console=plain`.
  - The root Gradle commands cover Fabric. For NeoForge use the
    [release build and installed checks](gradle/neoforge-porting.md#produce-release-jars).
    For Forge use the [Forge builds and checks](gradle/forge-porting.md#release-builds).
    A shared-code change needs all three loaders. Use the guarded workflow for
    full pre-publish validation.
- Before any publish or dry run for a new `mod_version`, add a
  concise per-release note file at `gradle/release-notes/<mod_version>.md`.
  Both stores use these notes as the file changelog. Reserve `CHANGELOG.md`
  for repository history. For loader-specific installation instructions,
  see the [loader notes overrides](gradle/modrinth-publishing.md#release-notes).
- Keep both stores' public copy in `gradle/modrinth-project-pages.md`. Preserve
  the Summary, Description and Live Update Record headings in that order.
  Keep operator instructions above Summary. Jar publishing remains independent.
  Check both listings with `python -B scripts/sync_modrinth_page.py` and
  `python -B scripts/sync_curseforge_page.py`. Follow the
  [listing guide](gradle/modrinth-project-pages.md#sync-the-listings) for the
  manual workflow and [CurseForge-only procedure](gradle/modrinth-project-pages.md#push-the-curseforge-description).
  Review any drift before editing. Use `--apply` locally or a fresh
  `apply=true` dispatch on current `main` only for an explicitly requested
  live update. CurseForge's short summary is check-only. Recheck both stores
  and record the result. Allow for CFWidget caching before considering a retry.
  Test write paths offline with `python -B -m unittest discover -s scripts`.
  When verifying a workflow change, follow the [recorded checks](gradle/modrinth-project-pages.md#live-update-record)
  on `main` with `apply=false`. Check the run SHA and step conclusions.
  A CurseForge-only run still tests both commands offline and must skip
  the live Modrinth step.
- After a real Modrinth publish succeeds, create an annotated Git tag for the
  released `mod_version`, using `v<mod_version>` such as `v2.7.0`. The tag must
  point at the exact commit used by the successful publish workflow, not a later
  docs-only or metadata-only follow-up commit.
- After pushing the release tag, create a GitHub Release from that tag. Use one
  GitHub Release per `mod_version`, even when Modrinth has multiple
  profile-suffixed versions for that mod version. Link both stores and their published
  version or file IDs. Confirm CurseForge moderation status separately.
  Download links can work while files are still under review.
- Keep the active `gradle/release-notes/<mod_version>.md` file updated as
  user-facing changes accumulate for that release. Put internal build,
  shim, CI, docs, and migration details in `CHANGELOG.md` and `TODO.md`
  instead.
- If multiple major changes happen in one session, stop between each major
  boundary to update `TODO.md`, update `CHANGELOG.md`, verify, and commit.
- Keep commits focused. Do not bundle unrelated Gradle migration, compatibility
  shims, docs cleanup, and publishing work into one commit.
- Before editing or committing, check `git status --short` and preserve any user
  changes that are unrelated to the current task.

## Local vs GitHub Validation

- Use the current `build` task for rapid development until the compatibility
  profile tasks are implemented.
- Once version profiles exist, use targeted profile builds when touching a
  specific Minecraft version and full supported-profile builds when touching
  shared code, Gradle metadata, resource expansion, packaging, or compat
  overlays.
- Keep the normal push/PR workflow fast. The expensive matrix should live in a
  manual GitHub Actions workflow before publishing.
- For this repo, smoke testing can be much simpler than Inventory Sort because
  there is one public mod jar. The important invariant is that the packaged jar
  launches on every exact Minecraft version listed in its profile metadata.
- `ciValidation` and `publishValidation` now include both client launch smoke
  and dedicated-server launch smoke. Use `smokeTestSelectedClients` or
  `smokeTestSelectedServers` for focused local checks, and use aggregate
  `smokeTestSelected` when validating workflow-shaped install-set filters.
- Run the guarded GitHub workflow for both stores unless the user explicitly
  requests local publishing. Validate all selected artifacts before any upload.
  Keep publishing secrets out of build and smoke jobs. For partial failures,
  inspect the upload receipts and retry only missing destinations and profiles.

## Major Change Boundaries

Examples of major boundaries for this project:

- Baseline cleanup or metadata correction.
- Gradle version-profile foundation.
- Java toolchain and CI workflow changes.
- Resource expansion for Minecraft, Java, and Mixin compatibility metadata.
- Boat capacity, passenger positioning, or renderer compatibility shims.
- Minecraft `26.x` remap vs non-remap build lane.
- Smoke-test launcher automation.
- Modrinth and CurseForge publishing automation.
- Release promotion from candidate to supported profiles.

## Current Direction

- Keep Bigger Boats server-side first with one jar per loader and release
  compatibility profile. Only Fabric jars depend on Fabric API.
- Keep NeoForge profiles in `modules/neoforge/profiles.json` separate
  from the Fabric release profiles. Only `"release": true` enables a range
  in Actions. Prefix its workflow selector with `neoforge-`. Keep new
  candidates out of the upload plan. Test the same jar on each listed
  NeoForge client and dedicated server. Document beta-only runtimes and
  distinguish the installed tests from the seven-client vanilla ride tests.
- Keep Forge pins in `modules/forge/profiles.json`. Use the `forge-`
  prefix only for release selectors. Audit a candidate on every listed
  client and server before setting `"release": true`. Check the exact
  release bytes again. Keep the 1.21.1 ride test separate from matrix
  coverage and keep every test mod out of the store jars.
- Preserve server-side gameplay support while keeping client installation
  optional and visual-only.
- Do not add new entities, items, recipes, blocks, or data files unless the
  feature explicitly requires them.
- Treat Minecraft version profiles as release compatibility groups, not
  necessarily one profile per exact patch version.
- Prefer the fewest unique build artifacts possible. Split release profiles or
  source compat groups only when one jar literally cannot cover the combined
  range because of compatibility requirements, dependency metadata, binary
  runtime behavior, or smoke-test failure.
- A profile should compile one jar from one anchor Minecraft version, list every
  Minecraft version that exact jar has passed smoke testing on, and publish only
  those tested game versions to both stores.
- `supported_minecraft_version_profiles` and
  `candidate_minecraft_version_profiles` list profile file names. Release
  folders and Modrinth version suffixes use each profile's `profile_id`, which
  can be broader than the file name.
- Fabric profiles `1.20-1.21.1`, `1.21.2-1.21.8`, `1.21.9-1.21.11`
  and `26.1-26.4.1` use the first three same-named source groups and `26.x`.
- For Fabric, build one non-remapped Java 25 jar on 26.1.2 for the seven stable
  26.x versions. Use `minecraft_dependency=exact` and keep an exact smoke
  runtime file for each version with its own Loader and Fabric API. Add
  versions only after testing the same jar on each client and server.
  A change to Fabric API's own Minecraft predicate alone does not require
  a separate release. Keep 26.3 Snapshot 1 retired from new releases.
- This mod should need fewer compatibility overlays than Inventory Sort, but do
  not collapse ranges by assumption. Let compile probes and launcher smoke tests
  prove where the API breaks are.
- Before publishing to either store, compile and build checks,
  release jar metadata checks, and launcher smoke tests must pass for every
  Minecraft version claimed by a compatibility-group profile.
- Keep `CHANGELOG.md` as the broad repo history. Keep store-facing release
  notes focused, version-specific, and user-facing in `gradle/release-notes/`.
- Critical compatibility surfaces are vanilla boat class/package placement,
  `getMaxPassengers`, passenger attachment positioning, renderer submit/extract
  method signatures, client-only class isolation, Mixin compatibility levels,
  and the Minecraft `26.x` Java/non-remap lane.
