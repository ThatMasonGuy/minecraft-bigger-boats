# Modrinth Publishing

Publishing uses the guarded Gradle tasks and manual GitHub Actions workflow
copied from Lifetime Stat Tracker.

## Required Setup

`gradle.properties` records the Bigger Boats Modrinth project id:

```properties
modrinth_project_id=AqXkZezn
```

Do not replace this with a donor project id.

Fabric API dependency project id:

```properties
modrinth_fabric_api_project_id=P7dR8mSH
```

## Gradle Tasks

```powershell
.\gradlew.bat publishValidation
.\gradlew.bat prepareModrinthUploads
.\gradlew.bat publishModrinthDryRun
.\gradlew.bat publishModrinth -Pmodrinth_confirm_publish=true
```

`publishValidation` builds supported profiles and runs live client plus
dedicated-server smoke tests before upload planning.

## GitHub Workflow

Use `.github/workflows/modrinth-publish.yml`.

Inputs:

- Keep `dry_run` enabled for validation-only runs.
- Use `release_profiles` to select comma-separated supported profiles.
  When splitting a release, validate all groups first and publish each
  profile exactly once from the same commit.
- `version_type`: `release`, `beta`, or `alpha`
- `requested_status`: `listed`, `unlisted`, or `draft`

Real publishes require the repository secret `MODRINTH_TOKEN`.

## Publish History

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

Per-version Modrinth changelogs live in:

```text
gradle/release-notes/<mod_version>.md
```

Keep each file focused on user-visible changes and installation guidance.
The 1.1.0 release used `gradle/release-notes/1.1.0.md`.
