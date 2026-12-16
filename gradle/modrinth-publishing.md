# Publishing to Modrinth and CurseForge

Use [Publish Modrinth and CurseForge](../.github/workflows/modrinth-publish.yml)
in GitHub Actions. The existing workflow filename preserves the dispatch URL.
Normal pushes and pull requests run the build and offline publisher tests.

## Setup

Keep both tokens in repository Actions secrets. The CurseForge secret is a
[project upload token](https://support.curseforge.com/support/solutions/articles/9000197321-curseforge-upload-api).
The account must have upload permission on Bigger Boats. The upload workflow
uses the following project IDs from `gradle.properties`.

| Store | Bigger Boats | Required Fabric API | Actions secret |
| --- | --- | --- | --- |
| [Modrinth](https://modrinth.com/mod/bigger-boats) | `AqXkZezn` | `P7dR8mSH` | `MODRINTH_TOKEN` |
| [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bigger-boats) | `1866973` | `306612` | `CURSEFORGE_TOKEN` |

## Release steps

1. Set `mod_version`, update the supported profiles and add
   `gradle/release-notes/<mod_version>.md`. Both stores receive this Markdown.
2. Run the workflow with `dry_run=true` and `destination=both`. Leave
   `release_profiles` empty for the full set. Use `version_type=release`
   and `requested_status=listed` for a public release. Beta and alpha are
   also supported. Draft and unlisted visibility require Modrinth only.
3. Review the per-profile logs and the `release-report-<attempt>` artifact.
   The dry run only reads the CurseForge version catalog, which requires
   its token. Check the exact game labels, loader, site IDs, Fabric API
   dependency and changelog before publishing.
4. Dispatch again on the approved commit with `dry_run=false`. All selected
   profiles run again. The workflow sends the same tested bytes to each
   selected store. CurseForge filenames include the range to distinguish
   files in the same project. The upload API returns a file ID before
   moderation necessarily finishes. Confirm public availability separately.
5. After successful uploads, create an annotated `v<mod_version>` tag at the
   exact publish SHA and push it. Create one GitHub Release linking both
   projects and their individual files. Verify download hashes, record
   run and file IDs, and commit updated evidence separately. Project pages
   and galleries are maintained separately from file uploads.

## How validation works

The preflight step reads supported profile names and resolves every game
label plus Fabric, Client and Server against CurseForge. Missing or
ambiguous names fail the run. The catalog repeats each Minecraft label in
categories 1 and 615. The resolver excludes both and uses the separate
mod version type for each Minecraft line. Each matrix worker calls
`publishModrinthDryRun`, which runs `publishValidation` for that profile.
The worker builds one jar and launches it on every exact client and dedicated
server. The workers receive no publishing secrets. Each validated artifact
contains the jar, smoke logs and Gradle's upload plan including SHA-512.

Only after all selected workers pass does `scripts/publish.py` verify every
downloaded artifact against the plan and checkout, prepare the store
metadata and, on a real run, submit the files. Modrinth receives the Gradle
payload. CurseForge receives its numeric game IDs, the same notes, a required
Fabric API relation and the matching release channel. Send the relation's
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
  may differ. Before submitting anything, check the Gradle plans as usual
  and compare all SHA-512 hashes with the listed Modrinth primary files.
  A missing or mismatched file stops the entire selection.
- To test locally, run `python -B -m unittest discover -s scripts` with Python
  3.11+ and `.\gradlew.bat publishModrinthDryRun` for the full local Gradle
  validation. The existing explicitly confirmed Gradle `publishModrinth`
  task remains Modrinth-only. Use the workflow for joint releases.

## Publish History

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
Keep each file focused on user-visible changes and installation guidance.
For example, see the [1.1.1 notes](release-notes/1.1.1.md).
