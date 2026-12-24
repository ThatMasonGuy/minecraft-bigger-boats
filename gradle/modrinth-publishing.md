# Publishing to Modrinth and CurseForge

Use [Publish Modrinth and CurseForge](../.github/workflows/modrinth-publish.yml)
in GitHub Actions. The existing workflow filename preserves the dispatch URL.
Normal pushes and pull requests run the build and offline publisher tests.

The release workflow publishes files and changelogs. Follow the separate
[listing guide](modrinth-project-pages.md#sync-the-listings) to check both
project pages or [update just the CurseForge description](modrinth-project-pages.md#push-the-curseforge-description)
when requested. Listing checks need no jar build or version bump.

## Choose files by loader

Leave `release_profiles` empty for four Fabric, two NeoForge and three Forge jars.
For a subset, use the exact comma-separated selectors below. Each selector
gets one validation job and one `validated-<selector>` artifact. The same
file goes to both stores when `destination=both`.

| Selector | Loader | Games | Modrinth version suffix |
| --- | --- | ---: | --- |
| `1.20-1.21.1` | Fabric | 9 | `+mc1.20-1.21.1` |
| `1.21.2-1.21.8` | Fabric | 7 | `+mc1.21.2-1.21.8` |
| `1.21.9-1.21.11` | Fabric | 3 | `+mc1.21.9-1.21.11` |
| `26.1-26.4.1` | Fabric | 7 | `+mc26.1-26.4.1` |
| `neoforge-1.20.2-1.21.1` | NeoForge | 7 | `+neoforge-mc1.20.2-1.21.1` |
| `neoforge-1.21.2-26.4.1` | NeoForge | 17 | `+neoforge-mc1.21.2-26.4.1` |
| `forge-1.20-1.20.4` | Forge | 5 | `+forge-mc1.20-1.20.4` |
| `forge-1.20.6-1.21.1` | Forge | 3 | `+forge-mc1.20.6-1.21.1` |
| `forge-1.21.3-26.4.1` | Forge | 16 | `+forge-mc1.21.3-26.4.1` |

For a Forge-only rehearsal, use `dry_run=true`, `destination=both` and
`release_profiles=forge-1.20-1.20.4,forge-1.20.6-1.21.1,forge-1.21.3-26.4.1`.
Only enabled [Forge ranges](../modules/forge/profiles.json) appear here.
Both stores use `bigger-boats-forge-mc<range>-<mod_version>.jar`.

For a NeoForge-only rehearsal, use `dry_run=true`, `destination=both`
and `release_profiles=neoforge-1.20.2-1.21.1,neoforge-1.21.2-26.4.1`.
For a mixed run use, for example, `26.1-26.4.1,neoforge-1.21.2-26.4.1`.
Duplicate or unknown names fail before the store lookup. NeoForge names
come from the enabled [profiles](../modules/neoforge/profiles.json).
The game list comes from the keys of `runtimes`, including the tested
[beta loader builds](smoke-tests.md#neoforge-candidates). The workflow's
`version_type` controls the mod's release channel independently.

## Setup

Keep both tokens in repository Actions secrets. The CurseForge secret is a
[project upload token](https://support.curseforge.com/support/solutions/articles/9000197321-curseforge-upload-api).
The account must have upload permission on Bigger Boats. The upload workflow
uses the following project IDs from `gradle.properties`.

| Store | Bigger Boats | Fabric API on Fabric files only | Actions secret |
| --- | --- | --- | --- |
| [Modrinth](https://modrinth.com/mod/bigger-boats) | `AqXkZezn` | `P7dR8mSH` | `MODRINTH_TOKEN` |
| [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bigger-boats) | `1866973` | `306612` | `CURSEFORGE_TOKEN` |

## Release steps

1. Set `mod_version`, update the supported profiles and add
   `gradle/release-notes/<mod_version>.md`. Both stores receive this Markdown.
   For loader-specific instructions see [release notes](#release-notes).
2. Run the workflow with `dry_run=true` and `destination=both`. Leave
   `release_profiles` empty for the full set. Use `version_type=release`
   and `requested_status=listed` for a public release. Beta and alpha are
   also supported. Draft and unlisted visibility require Modrinth only.
3. Review the per-profile logs and the `release-report-<attempt>` artifact.
   The dry run only reads the CurseForge version catalog, which requires
   its token. Check the exact game labels, loader, site IDs, dependencies
   and changelog before publishing.
4. Dispatch again on the approved commit with `dry_run=false`. All selected
   profiles run again. The workflow sends the same tested bytes to each
   selected store. CurseForge filenames include the range to distinguish
   files in the same project. The upload API returns a file ID before
   moderation necessarily finishes. Confirm public availability separately.
5. After successful uploads, create an annotated `v<mod_version>` tag at the
   exact publish SHA and push it. Create one GitHub Release linking both
   projects and their individual files. Verify download hashes, record
   run and file IDs, and commit updated evidence separately. Project pages
   and galleries are maintained separately from file uploads. Compare the
   public text with the [shared copy](modrinth-project-pages.md#sync-the-listings)
   and check the loader filters. Only change live listings when requested.

## How validation works

The preflight step reads supported profile names and resolves every game
label plus the selected loaders, Client and Server against CurseForge. Missing or
ambiguous names fail the run. The catalog repeats each Minecraft label in
categories 1 and 615. The resolver excludes both and uses the separate
mod version type for each Minecraft line. A Fabric worker calls
`publishModrinthDryRun`, which runs `publishValidation` for that profile.
A NeoForge worker builds the release and test jars separately, installs
only its pinned runtimes and runs [installed client and server checks](neoforge-porting.md#verify-the-exact-release-file)
under Xvfb. The disposable CI server uses the same EULA setting as the
Fabric smoke job. A [Forge worker](forge-porting.md#release-builds) runs the
same checks with Forge installations. The separate seven-client tests
run locally or, for Forge, in the manual candidate workflow.

Validation workers receive no publishing secrets. Each validated artifact
contains the mod jar, launch logs and an upload plan including SHA-512.
Both native loaders save a report of each exact game, loader pin and
side. Forge also checks the source commit and individual log hashes.
The worker and upload job compare the report to the checked-out profile,
verify pass markers and match the jar SHA-256. They read the packaged TOML
files together to check the mod version, dependencies and exact game list.

Only after all selected workers pass does `scripts/publish.py` verify every
downloaded artifact against the plan and checkout, prepare the store
metadata and, on a real run, submit the files. Modrinth receives one
loader per file. CurseForge receives the numeric IDs for that loader,
the exact games, Client and Server. Both stores receive the same notes
and release channel for a given jar. Only Fabric depends on Fabric API.
For Fabric, send the required CurseForge relation's
`projectID` as the JSON integer `306612`. The live API rejects a quoted ID
even though the upload documentation shows one.

## Recovery

- If validation fails, inspect the failed profile's logs. No upload step runs
  until all profiles pass. Retry the failed validation jobs as needed.
- If a store upload fails, inspect the job summary and `uploaded.txt` in
  the release report. Check both storefronts, including files under review,
  before retrying. A lost response can mean that the store received the file.
  Upload requests are never automatically retried.
- Dispatch from the same commit with `destination=curseforge` or
  `destination=modrinth` and a comma-separated `release_profiles` list of
  only the missing profile names. Existing Modrinth version numbers stop a
  real run before uploads. Check CurseForge's author dashboard for duplicates.
- If Modrinth already lists the file, use `destination=curseforge` with
  `modrinth_run_id` set to the original Actions run number from the URL
  (`/runs/<id>`). Select only the profiles uploaded in that run that are
  missing from CurseForge. Group them by source run and dry-run each group
  first. This reuses the exact validated jars, including their manifest
  ordering. Leave the input blank for normal releases.
- Recovery requires a completed manual publish run on this repository's
  `main`, a successful validation job for every selected profile, and
  unexpired artifacts. Only publisher and release documentation changes
  may differ. Before submitting anything, check the plans as usual
  and compare loader, games, version, filename and SHA-512 against the
  listed Modrinth primary files. Use the original selector including
  `neoforge-` or `forge-` for native loader recovery.
  A missing or mismatched file stops the entire selection.
- To test locally, run `python -B -m unittest discover -s scripts` with Python
  3.11+. The root `publishModrinthDryRun` and explicitly confirmed
  `publishModrinth` Gradle tasks handle Fabric on Modrinth only.
  Use the workflow for NeoForge, Forge and joint releases.

## 1.3.0 dry run

The [both-store rehearsal](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51547569858)
on 2026-12-24 used `64e121ccb31570fc22ecd682b8b7c67b44fbb688`,
`dry_run=true`, `destination=both`, `release`, `listed` and no profile
filter. Maven Central returned HTTP 429 for Gson before the newer NeoForge
worker compiled. Retrying the failed job on the same commit completed
all nine profiles. The [release job](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51547569858/job/159325354391)
generated the plans and skipped **Verify all jars and publish**.
The report contained 18 JSON files and no upload receipts.

The [audit](verification/1.3.0-rehearsal.json) covers 52 Fabric, 48
NeoForge and 48 Forge launches. Fabric pins are shown as Loader/API.
The plan entries are SHA-256 digests of each JSON file. The release
notes digest covers the trimmed Markdown sent to the stores. The
downloaded jars matched both sets of SHA-512 values. Replaying all
18 requests against mocks reproduced their metadata and exact bytes.
CurseForge returned 7498 for Forge, 7499 for Fabric, 10150 for NeoForge,
9638 for Client and 9639 for Server. Only Fabric had a required dependency.

Use the hosted files for comparison. All compiled classes matched the
Windows builds. Fabric 26.x differed in the order of the manifest's
client entries and the older NeoForge jar in `pack.mcmeta` line endings.
The other seven files matched byte for byte. No public files were created.

## NeoForge dry run

[Run 50186384159](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50186384159)
on `ec7c24bba316dbda1ef0abe9244b85b651ac68b3` passed with both NeoForge
selectors, `destination=both`, `dry_run=true`, `version_type=release`
and `requested_status=listed`. It kept `mod_version=1.1.1` for testing.
The [installed checks](smoke-tests.md#release-build-evidence) passed on
all 23 versions.

The live CurseForge catalog returned `10150` for NeoForge, `9638` for
Client and `9639` for Server. Keep resolving these IDs per dispatch.
Downloaded `release-report-1` and both validated artifacts. Each pair
of plans matched the jar SHA-512, exact game list, loader and notes.
Neither included a Fabric API dependency. There were no upload receipts.

The separate six-profile local rehearsal combined these two builds with
the archived Fabric files from [run 49736330522](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49736330522).
All eight Fabric plans matched the Modrinth plans and corrected CurseForge
release records. No store received a file in either rehearsal.

## Publish History

### 1.3.0 on 2026-12-24

[PR #14](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/14) added Forge. The annotated tag and
[GitHub Release v1.3.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.3.0) point to
`e680f299d59a4f412d368a72ea3c62f060f861d3`, the merge commit used for both runs.

Both runs used all nine profiles, the release channel and listed visibility.
The [main dry run](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51557692183) passed 148 launches after two validation
retries for a Maven Central HTTP 429 on JUnit and a Minecraft asset
download failure. GitHub skipped the upload step.

The [publish run](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51562415066) repeated all 148 launches.
The first attempt stopped when the 1.20.2 asset download failed, before
the release job ran. Retrying only the failed job completed validation.
GitHub uploaded each file once per store.

| Loader | Minecraft | Modrinth | CurseForge |
| --- | --- | --- | --- |
| Fabric | 1.20–1.21.1 | [27PC4sIL](https://modrinth.com/mod/bigger-boats/version/27PC4sIL) | [10573111](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573111) |
| Fabric | 1.21.2–1.21.8 | [fOMwYDf7](https://modrinth.com/mod/bigger-boats/version/fOMwYDf7) | [10573113](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573113) |
| Fabric | 1.21.9–1.21.11 | [IIMrn8tG](https://modrinth.com/mod/bigger-boats/version/IIMrn8tG) | [10573114](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573114) |
| Fabric | 26.1–26.4.1 | [kZe2A1j3](https://modrinth.com/mod/bigger-boats/version/kZe2A1j3) | [10573115](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573115) |
| NeoForge | 1.20.2–1.21.1 | [IgeZrST5](https://modrinth.com/mod/bigger-boats/version/IgeZrST5) | [10573116](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573116) |
| NeoForge | 1.21.2–26.4.1 | [q2qhdDtU](https://modrinth.com/mod/bigger-boats/version/q2qhdDtU) | [10573117](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573117) |
| Forge | 1.20–1.20.4 | [58LrAW3z](https://modrinth.com/mod/bigger-boats/version/58LrAW3z) | [10573118](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573118) |
| Forge | 1.20.6–1.21.1 | [yhOeNvtz](https://modrinth.com/mod/bigger-boats/version/yhOeNvtz) | [10573120](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573120) |
| Forge | 1.21.3–26.4.1 | [64IkYl07](https://modrinth.com/mod/bigger-boats/version/64IkYl07) | [10573121](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10573121) |

Modrinth listed all nine versions. The CurseForge author dashboard
marked all nine files as Approved and the public Files tab showed them.
Each store's loader filters returned four Fabric, two NeoForge and three
Forge files for 1.3.0. Only the Fabric files require Fabric API.

All 18 downloads matched the validated jars byte for byte. Both dry runs
produced identical jars. See the [SHA-256 and SHA-512 hashes and validation
jobs](verification/1.3.0-release.json).

The [pre-merge rehearsal](#130-dry-run) records the exact loader pins
and catalog IDs. See the [Forge guide](forge-porting.md#verified-builds)
for the two multiplayer tests. The [main build](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51557652987)
and [tag build](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51567531801) each produced
seven jars identical to the published files.

### 1.2.1 on 2026-12-18

[PR #12](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/12) extended the existing Fabric and NeoForge jars to Minecraft 26.4.1.
The annotated tag and [GitHub Release v1.2.1](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.2.1) point to
`69ce12457ce3991bc928c682965cb38090e4957f`. [Dry run 50201511207](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50201511207)
used the same tree. Maven Central returned HTTP 429 during the first
Fabric dependency download. Retried the failed job before publishing.
The separate [tag build](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50206975636) also needed a
retry during dependency resolution. Neither retry repeated any upload.

The [publish run 50204753150](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204753150) covered
`26.1-26.4.1,neoforge-1.21.2-26.4.1` with `destination=both`,
`version_type=release` and `requested_status=listed`.
The other four profiles remain on 1.2.0. Both expanded ranges passed
[all 48 launch checks](smoke-tests.md#publish-evidence).
CurseForge resolved 26.4.1 as `17636`.

| Loader | Minecraft | Modrinth | CurseForge |
| --- | --- | --- | --- |
| Fabric | 26.1–26.4.1 | [aEpghhVW](https://modrinth.com/mod/bigger-boats/version/aEpghhVW) | [10398694](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10398694) |
| NeoForge | 1.21.2–26.4.1 | [72ZqawJR](https://modrinth.com/mod/bigger-boats/version/72ZqawJR) | [10398696](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10398696) |

Both Modrinth versions were listed and both CurseForge files were
approved. All four downloads matched the corresponding validated jar
byte for byte. The [main build](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204724876),
dry run and release produced identical files for both profiles. All 19
compiled classes matched the previous 1.2.0 downloads.

#### 1.2.1 SHA-512 checksums

- `26.1-26.4.1`
  `dc692d62a6e913a60b28ecd1590a08305a12bd75f3265da69cb1f4625d1d7fc1562e8eb42286e1c115a5c4f7c93fdd5f04b02784b69e739dea108c0664f04ac4`
- `neoforge-1.21.2-26.4.1`
  `d893a988d7ee7ea8323b044149d961511d79897ef700412c0d49e7064995858569eb4e764bd77f121509079310c2b636810fb88b51e40e71168e7ec602848b6f`

### 1.2.0 on 2026-12-18

[PR #11](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/11) closed [issue #7](https://github.com/ThatMasonGuy/minecraft-bigger-boats/issues/7).
The annotated tag and [GitHub Release v1.2.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.2.0)
point to `88de0de1bfa48420fe2fff36f63a4bd5c081e5a8`, the exact merge used for publishing.
[Dry run 50192996080](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50192996080) used the same tree.
[Publish run 50195356853](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50195356853) repeated all 96
[client and server launches](smoke-tests.md#publish-evidence) before uploading.
Both used all six profiles, `destination=both`, `version_type=release`
and `requested_status=listed`.

| Loader | Minecraft | Modrinth | CurseForge |
| --- | --- | --- | --- |
| Fabric | 1.20–1.21.1 | [KoKlEGD9](https://modrinth.com/mod/bigger-boats/version/KoKlEGD9) | [10397702](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10397702) |
| Fabric | 1.21.2–1.21.8 | [X7oTvEdJ](https://modrinth.com/mod/bigger-boats/version/X7oTvEdJ) | [10397703](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10397703) |
| Fabric | 1.21.9–1.21.11 | [16AWofW0](https://modrinth.com/mod/bigger-boats/version/16AWofW0) | [10397704](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10397704) |
| Fabric | 26.1–26.4 | [Qun9lHNp](https://modrinth.com/mod/bigger-boats/version/Qun9lHNp) | [10397705](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10397705) |
| NeoForge | 1.20.2–1.21.1 | [ZmYuCXOo](https://modrinth.com/mod/bigger-boats/version/ZmYuCXOo) | [10397706](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10397706) |
| NeoForge | 1.21.2–26.4 | [IaieKlR5](https://modrinth.com/mod/bigger-boats/version/IaieKlR5) | [10397707](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10397707) |

Verified both stores' plans against the live CurseForge IDs, loader tags,
exact Minecraft versions and [shared changelog](release-notes/1.2.0.md).
Only Fabric files require Fabric API. All six Modrinth versions were listed.
CurseForge marked all six files Approved, and each appeared in the public
file list. Downloaded all 12 files and compared each pair byte for byte with
its tested jar.

CurseForge served the download links while the author dashboard still
showed Under Review. Use the dashboard status and public file list to
confirm approval independently of the checksum check.

#### 1.2.0 SHA-512 checksums

- `1.20-1.21.1`
  `9add29824441e8de745a668701a959c8d366b549894a2ef3969a0431ced29d7635241afb6638ac5a5770b6ebed820ec7c0cc72ec5a95a06ef3e8d688573c03b5`
- `1.21.2-1.21.8`
  `b95ac391760e4be277ab31ff18c5db5b21188673f2d6e3f9aff736a7ac0b25752bb6b7737be670e96c2fed60a12e651fd27b286e58d41caf0ae3e3a903224962`
- `1.21.9-1.21.11`
  `6da6d72f85ec068e95a71ffb2e6a0bdbc8f4de50b78d90a011e27ff0f08cd0a5f243fa735266fd37a84ab9e756acc1d735e891625e4e3b3a152641146545e0d2`
- `26.1-26.4`
  `67e4beaaa7ee7e148510578a50d8262350b2aaa15e56466222caff6188196a0a41d0481f5a660bb7de59d63a1271ec68a07e00c00af96eb032fee715ebce6cc0`
- `neoforge-1.20.2-1.21.1`
  `5ec1d9a0829279abfe801be7dbf4dd248f351a8cb49e7122d303226d143119038e3446f0c907d0ce11beb006a43be2ab907ce8e15954dbadd2616696583ffb66`
- `neoforge-1.21.2-26.4`
  `2a61db751579553d6b06f9230286d175c77f232bd752f2b6d86ba12fc48a03c2ddeb5808f932f8762f05c75fc8869ce18a3c344aea49f322a36822046981985f`

### 1.1.1 on 2026-12-16

The [GitHub Release v1.1.1](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.1.1)
and its annotated tag point to `3b8a4043461c209d803158c71948b73c6f6d2aa2`.
[Dry run 49736330522](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49736330522) validated all four profiles.
The merge had the same tree. The packaged jars passed all 25 client
launches and all 25 dedicated-server checks again before upload.

| Minecraft | Build and Modrinth run | Modrinth version | CurseForge run | CurseForge file |
| --- | --- | --- | --- | --- |
| `1.20-1.21.1` | [49739763772](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49739763772) | [aNjbfn59](https://modrinth.com/mod/bigger-boats/version/aNjbfn59) | [49744579081](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49744579081) | [10350743](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10350743) |
| `1.21.2-1.21.8` | [49742560259](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49742560259) | [ZMcvkrXY](https://modrinth.com/mod/bigger-boats/version/ZMcvkrXY) | [49744685143](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49744685143) | [10350751](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10350751) |
| `1.21.9-1.21.11` | [49742560259](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49742560259) | [XtnheB9k](https://modrinth.com/mod/bigger-boats/version/XtnheB9k) | [49744685143](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49744685143) | [10350752](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10350752) |
| `26.1-26.4` | [49742560259](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49742560259) | [LJ3T71Kp](https://modrinth.com/mod/bigger-boats/version/LJ3T71Kp) | [49744685143](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49744685143) | [10350753](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files/10350753) |

The first run uploaded `aNjbfn59` before CurseForge rejected the quoted
dependency ID. The second run targeted only the remaining Modrinth files.
All four public Modrinth downloads matched the tested artifacts byte for
byte. The listings had the expected game versions, notes and Fabric API
dependency.

[PR #10](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/10) corrected the ID type
and added verified recovery. The CurseForge runs used publisher
`92731c562e35734a34bb500eae869f31a9f6ce9e` and the original build artifacts
after dry runs [49743981650](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49743981650)
and [49744422581](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49744422581).
All four files appeared on the public CurseForge listing with the correct
game versions and a required Fabric API dependency. Downloaded all eight
public files. Each pair matched byte for byte and had the same SHA-512 as
the corresponding validated artifact.

#### Published SHA-512 checksums

- `1.20-1.21.1`
  `078b645a8c1153e4c7be7891eca345b08a4406cfade031958e0c95a00da957ec6530c01f64172973a77956aae5bbf924da9d1d2aea5f1f3c5fcba85139292dd3`
- `1.21.2-1.21.8`
  `080556a408e078e7d91fe6f100ea5bcd435495c881ac4be502b0f4ef42d91798b9ebae767d3bf33796093fab180492aa6a60bf98259efcfcc16edd9d43b8aa15`
- `1.21.9-1.21.11`
  `4c80830f606b15fb6fb9c88b910738c49a926632ed06270dea7f50fcf5555a2a5935e4d0473dab1ac0191670d389c01649b71e59a4098f3635d954de2b485eab`
- `26.1-26.4`
  `44b459f07f474f9a8d781dfbae17505c4c91105b0b138078c0688c95966ecc7359aeb1d576ba2e691320247ba9d8359862aed5d3fc082523ea7cdc9add19e93a`

### 1.1.0 on 2026-12-16

The four scoped dry runs on `f98ed04` validated all eight profiles.
The merge had the same tree. The four guarded publish runs used
`dry_run=false`, `version_type=release` and `requested_status=listed` on
`4e0ae4f8bc4a45d324105c8b2075faf6ae22692d`. The annotated tag for the
[GitHub Release v1.1.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.1.0) points to that commit.

| Minecraft profile | Dry run | Publish | Modrinth |
| --- | --- | --- | --- |
| `1.20-1.21.1` | [49726791797](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726791797) | [49728884368](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728884368) | [KIyHpxzM](https://modrinth.com/mod/bigger-boats/version/KIyHpxzM) |
| `1.21.2-1.21.8` | [49726798303](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726798303) | [49728891026](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728891026) | [uIunf2II](https://modrinth.com/mod/bigger-boats/version/uIunf2II) |
| `1.21.9-1.21.11` | [49726804855](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726804855) | [49728897637](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728897637) | [hRPxrkHG](https://modrinth.com/mod/bigger-boats/version/hRPxrkHG) |
| `26.1-26.1.2` | [49726804855](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726804855) | [49728897637](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728897637) | [z9hh2LYn](https://modrinth.com/mod/bigger-boats/version/z9hh2LYn) |
| `26.2` | [49726804855](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726804855) | [49728897637](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728897637) | [FlKms6a7](https://modrinth.com/mod/bigger-boats/version/FlKms6a7) |
| `26.3-snapshot-1` | [49726811591](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726811591) | [49728903314](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728903314) | [xwaEJ0LW](https://modrinth.com/mod/bigger-boats/version/xwaEJ0LW) |
| `26.3` | [49726811591](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726811591) | [49728903314](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728903314) | [7vNIeTEW](https://modrinth.com/mod/bigger-boats/version/7vNIeTEW) |
| `26.4` | [49726811591](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49726811591) | [49728903314](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49728903314) | [HRkWKvKy](https://modrinth.com/mod/bigger-boats/version/HRkWKvKy) |

Downloaded and checked all eight public jars against their Modrinth SHA-512
hashes. Verified all 26 Minecraft labels, the required Fabric API dependency,
release notes and packaged classes.

### Previous releases

- 2026-12-11. Run `48728615671` published 1.0.2 for Minecraft 26.3
  (`xlweyC6E`) and 26.4 (`Cug20dfv`).

- 2026-06-24: `1.0.1` was published by GitHub Actions run `28088910843` attempt
  2 from commit `fe4617029325685b16b2d83ca85fd6100a52a9ed` with
  `dry_run=false`, `version_type=release`, and `requested_status=listed`.
- Modrinth version ids:
  - `1.0.1+mc1.20-1.20.4`: `aTLCkiqE`
  - `1.0.1+mc1.20.5-1.21.10`: `C13qBFnM`
  - `1.0.1+mc1.21.11`: `638gxoL5`
  - `1.0.1+mc26.1-26.1.2`: `ViIEU5Hi`
  - `1.0.1+mc26.2`: `7jcZxjqL`
  - `1.0.1+mc26.3-snapshot-1`: `gNaGk4dn`
- 2026-06-13: `1.0.0` was published by GitHub Actions run `27429801346` from
  commit `61113dbe297c96f7b132dfd1ce77d010dc519b7f` with `dry_run=false`,
  `version_type=release`, and `requested_status=listed`.
- Modrinth version ids:
  - `1.0.0+mc1.20-1.20.4`: `7VszMwsz`
  - `1.0.0+mc1.20.5-1.21.10`: `Wn7e3XTl`
  - `1.0.0+mc1.21.11`: `sb9snz5O`
  - `1.0.0+mc26.1-26.2-pre-3`: `7SOT3TOv`

## Release Notes

The workflow reads `gradle/release-notes/<mod_version>.md` for both stores.
Keep installation guidance accurate for every loader. Both stores use
the shared file by default. If `gradle/release-notes/forge/<mod_version>.md`
or `gradle/release-notes/neoforge/<mod_version>.md` exists, both stores
use the override for that loader alone. The
[NeoForge rehearsal notes](release-notes/neoforge/1.1.1.md) leave the
[published Fabric 1.1.1 notes](release-notes/1.1.1.md) intact. The
rehearsal does not create a new version or update the project page.
