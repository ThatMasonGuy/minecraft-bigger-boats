# Bigger Boats project listings

Keep the summary and description in sync on [Modrinth](https://modrinth.com/mod/bigger-boats)
(`AqXkZezn`) and [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bigger-boats)
(`1866973`). The [file workflow](modrinth-publishing.md) publishes the
jars and their changelogs. Listing changes use a separate
[manual workflow](../.github/workflows/sync-store-pages.yml). The project
icon is `src/main/resources/assets/bigger-boats/icon.jpg`.

## Sync the listings

Use the Summary and Description below as the source for both stores.
The [shared parser](../scripts/store_page.py) requires exactly one Summary,
Description and Live Update Record heading, in that order. The short summary
fits on one line of up to 256 characters. The body includes everything
after Description up to Live Update Record, including the feedback link.
Keep instructions here and verification history below the public copy.

From the repository root, check the working tree with Python 3.11 or newer.
These commands need no author credentials. They exit zero on a match and
report differences or errors with a nonzero exit code.

```powershell
python -B scripts/sync_modrinth_page.py
python -B scripts/sync_curseforge_page.py
```

If a listing differs, check the project identity and review the difference.
For a requested edit, update the copy here first. Check version claims against
[the compatibility table](../COMPATIBILITY.md) and get the change committed
and reviewed. Local commands include uncommitted edits.

### Push the CurseForge description

**Check first.** With the reviewed copy on `main`, run the following from
this checkout using the GitHub CLI. This selects only project `1866973`.

```powershell
gh workflow run sync-store-pages.yml --ref main -f destination=curseforge -f apply=false
```

[Verify this run](#verify-the-result). Stop if it matches, the identity
check fails or the read fails. The short summary is check-only. If only
that field differs, report it separately. An authorized summary edit uses
[General in the author portal](https://authors.curseforge.com/#/projects/1866973/general).

**Authorized description push only.** Use this command only when the owner
has requested a live update and the long description differs as expected.
It leaves the short summary, Modrinth, files and version notes untouched.

```powershell
gh workflow run sync-store-pages.yml --ref main -f destination=curseforge -f apply=true
```

**Local alternative for the same authorized push.** From a clean checkout
matching `origin/main`, run `python -B scripts/sync_curseforge_page.py --apply`
in place of the GitHub dispatch. Choose one write path. Always verify the result.

### Run both commands from GitHub

The [manual workflow](../.github/workflows/sync-store-pages.yml) defaults
to checking both stores. For Modrinth alone use `destination=modrinth`.

```powershell
gh workflow run sync-store-pages.yml --ref main -f destination=both -f apply=false
```

GitHub [requires the workflow on the default branch](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch).
It runs the offline tests first. Both read checks run even if Modrinth
reports drift. Pushes, PRs and releases never dispatch this workflow.

For a separately authorized update, select only the affected stores and
set `apply=true`. Writes require a new dispatch on the current `main` commit.
Modrinth runs first when both are selected. Its failure stops the CurseForge
write. If the second store fails, the first change may already be live.
For an authorized Modrinth-only edit from a clean checkout of `origin/main`,
the local alternative is `python -B scripts/sync_modrinth_page.py --apply`.

### Verify the result

Use the exact run URL printed by `gh workflow run`. Replace `<run-id>` with
the numeric ID in that URL. Check the commit and inspect the logs even when
a check fails.

```powershell
gh run watch <run-id> --exit-status
gh run view <run-id> --json headSha,conclusion,url,jobs
gh run view <run-id> --log
```

- Confirm the expected SHA. Check that the chosen steps ran and the others
  were skipped. A CurseForge-only run should skip Modrinth. Look for
  `CurseForge 1866973 summary and rendered description match modrinth-project-pages.md`
  and, when selected, `Modrinth AqXkZezn summary and body match modrinth-project-pages.md`.
- After an edit, repeat the read-only check for both stores. A successful
  HTTP response alone cannot verify an edit. A verified description with
  a different short summary still produces a failed CurseForge check.
  Record the date, commit, run URL and result under Live Update Record.
- After a timeout, rejection or stale read, check the live state before
  doing anything else. Allow for moderation and up to an hour of
  [CFWidget caching](https://cfwidget.com/). Repeat the check with
  `apply=false` or use a direct read key. Never replay a write to verify it.
  Resolve any remaining drift before a new authorized dispatch for just
  the affected store.

### Credentials and request details

| Command | Compares | Authorized changes | Author secret |
| --- | --- | --- | --- |
| [Modrinth](../scripts/sync_modrinth_page.py) | Exact summary and Markdown | [PATCH](https://docs.modrinth.com/api/operations/modifyproject/) changed fields only | `MODRINTH_TOKEN` |
| [CurseForge](../scripts/sync_curseforge_page.py) | Summary and rendered HTML | Long description only | `CURSEFORGE_TOKEN` |

Each store step receives its own author secret only for a requested write.
Locally the scripts consult the environment, then the ignored root `.env`,
only when a supported field needs writing. Keep secrets out of command
arguments, logs and Git. Neither script follows redirects or retries writes.

The default CurseForge read uses CFWidget without credentials. To use
[direct reads](https://docs.curseforge.com/rest-api/#get-mod-description),
set `CURSEFORGE_CORE_API_KEY` in the environment or as a separate Actions
secret. This read key goes only to `api.curseforge.com`. The comparison
checks level-two headings, paragraphs, bullets, bold text, inline code and
link targets. Keep one paragraph per line and test any new formatting.

The [community-tested description endpoint](https://github.com/btwonion/mc-readme-sync/actions/runs/34520295906)
is undocumented in the [CurseForge upload guide](https://support.curseforge.com/support/solutions/articles/9000197321-curseforge-upload-api).
The command sends one `POST` to
`https://minecraft.curseforge.com/api/projects/1866973/update-project`
with `X-Api-Token` and one multipart field named `metadata`. Its JSON contains
only `description` (the Markdown body) and `descriptionType` (`markdown`).
The command reads the rendered result back and reports summary drift separately.

## Summary

Fit up to eight riders in a vanilla Minecraft boat. Set the limit on your Fabric, NeoForge or Forge server. Players can join without the mod.

## Description

Take your whole crew across the water in the boat you already have. Bigger Boats lets four riders share a vanilla boat by default. You can choose any limit from one to eight, including the driver and mobs. There are no new items, recipes or boat types.

## Install Bigger Boats

Install one jar on your Minecraft Java server. Choose the file that matches your loader and Minecraft version.

- **Fabric** supports Minecraft 1.20 through 26.4.1. Install Fabric API for your Minecraft version too.
- **NeoForge** supports Minecraft 1.20.2 through 26.4.1. You only need NeoForge and Bigger Boats.
- **Forge** supports Minecraft 1.20 through 26.4.1, except 1.20.5 and 1.21.2. Install the Forge file that lists your Minecraft version.

Forge support starts with Bigger Boats 1.3.0. Only Fabric needs Fabric API.

Players can join and ride with a vanilla client. Installing Bigger Boats on the client is optional. With three or more riders, it spaces them along the boat and stretches the model to fit. Boats with one or two riders keep their vanilla look.

## Set up six seats

Start the server once to create `config/bigger-boats.properties`. Set `maxPassengers=6` and restart the server. In single-player, open a world once to create the file, then close and reopen the world after editing it. Existing settings carry over when you update.

## Feedback and feature requests

Missing a Minecraft version or have an idea for Bigger Boats? [Open a GitHub issue](https://github.com/ThatMasonGuy/minecraft-bigger-boats/issues/new) and include your Minecraft version and loader.

## Live Update Record

- 2026-12-24. Published the approved Forge wording from [main at 66747a6](https://github.com/ThatMasonGuy/minecraft-bigger-boats/commit/66747a6b235b896e81b23d7c2567ad99dbaba5ed).
  Both stores matched the previous copy before editing. The [read-only check](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51576819838)
  found the expected differences in both summaries and descriptions.
  Saved the CurseForge summary in General and verified it after reloading.
  The [both-store update](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51577016435)
  changed Modrinth. The immediate read by ID still returned the old copy,
  so the job failed and skipped CurseForge. The project slug returned the
  new text first, followed by the ID.

  After the [CurseForge-only check](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51577108229),
  the [CurseForge-only update](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51577164165)
  submitted the description once. Both runs skipped Modrinth. Both public
  pages showed the exact summary and identical descriptions, including
  the three loader bullets, configuration examples and feedback link.
  The [initial readback](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51577375329)
  matched Modrinth while CFWidget still served the old copy. After the
  cache refreshed, both local commands and the [final read-only check](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/51587098358)
  matched both stores. All 21 offline listing tests passed and the write
  guard was skipped on that check. No writes were repeated. Galleries,
  files and release notes stayed unchanged.

- 2026-12-24. Published [1.3.0 for all three loaders](modrinth-publishing.md#publish-history).
  Checked the summary and description on both stores before and after release.
  Both read-only commands matched. At release time the copy described
  Fabric and NeoForge and recommended 1.2.1 for Minecraft 26.4.1.
  The [Forge proposal](https://github.com/ThatMasonGuy/minecraft-bigger-boats/blob/70720229bd46210d79b36326d3b3201014d3d23d/gradle/modrinth-project-pages.md#forge-copy-for-review)
  was separate from the synced fields. No listing or gallery changes.

- 2026-12-20. Verified the [PR #13](https://github.com/ThatMasonGuy/minecraft-bigger-boats/pull/13)
  workflow on `main` at [f836690](https://github.com/ThatMasonGuy/minecraft-bigger-boats/commit/f8366904af537cee14c6cb0460bda9e9acb5474f).
  Both runs used `apply=false`, passed 21 offline tests and skipped the
  write guard. [Both stores](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50608385141)
  matched the checked-in summary and description. Modrinth returned
  exact Markdown and CFWidget returned matching rendered HTML.
  The [CurseForge-only job](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50608392585/job/156158935902)
  reported `Modrinth summary and description` as `skipped`. Its log shows
  only the CurseForge CLI ran after tests, and the listing matched.
  No live changes were made. Direct Core API reads and write requests
  remain verified with mocks only.

- 2026-12-18. Updated both public descriptions for 26.4.1 and checked
  the install instructions against the copy above. Verified both
  [1.2.1 file pairs](modrinth-publishing.md#publish-history) and
  confirmed CurseForge approved both files.

- 2026-12-18. Published 1.2.0 on both stores. Verified the Modrinth summary,
  description, Fabric and NeoForge filters, optional client and required
  server. Confirmed all six files were approved in the CurseForge dashboard.
  Checked the public summary, description, loader labels and file IDs.
  See [all six pairs of files](modrinth-publishing.md#publish-history).

- 2026-12-16. Published four 1.1.1 jars covering 25 stable versions.
  Verified the live summary and description still match this file and the
  client remains optional. [Publish history](modrinth-publishing.md#publish-history)
  links all four Modrinth versions.

- 2026-12-16. Published all eight 1.1.0 Fabric jars. Synced the configuration
  instructions and verified both the summary and description against the
  public API. The listing reports client optional and server required.
  [Publish history](modrinth-publishing.md#publish-history) links every file.

- 2026-06-13: Updated the live Modrinth summary, description, license, and icon
  through the Modrinth API.
- 2026-06-13: Modrinth accepted PATCH requests for `client_side=optional` and
  `server_side=required`; after the first version upload the project reads back
  as `project_type=mod`, `client_side=optional`, and `server_side=required`.
- 2026-06-13: Published `1.0.0` as listed Modrinth versions `7VszMwsz`,
  `Wn7e3XTl`, `sb9snz5O`, and `7SOT3TOv`.
- 2026-06-24: Published `1.0.1` as listed Modrinth versions `aTLCkiqE`,
  `C13qBFnM`, `638gxoL5`, `ViIEU5Hi`, `7jcZxjqL`, and `gNaGk4dn`, adding
  stable `26.2` and `26.3-snapshot-1` support.
