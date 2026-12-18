# Bigger Boats project listings

Keep the summary and description in sync on [Modrinth](https://modrinth.com/mod/bigger-boats)
(`AqXkZezn`) and [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bigger-boats)
(`1866973`). The [file workflow](modrinth-publishing.md) publishes the
jars and their changelogs. Edit the listings separately. Copy the summary
and the body between Description and Live Update Record, including the
feedback link. The project icon is `src/main/resources/assets/bigger-boats/icon.jpg`.

## Summary

Fit up to eight riders in a vanilla Minecraft boat. Set the limit on your Fabric or NeoForge server. Players can join without the mod.

## Description

Take your whole crew across the water in the boat you already have. Bigger Boats lets four riders share a vanilla boat by default. You can choose any limit from one to eight, including the driver and mobs. There are no new items, recipes or boat types.

## Install Bigger Boats

Install one jar on your Minecraft Java server. Choose the file that matches your loader and Minecraft version.

- **Fabric** supports Minecraft 1.20 through 26.4.1. Install Fabric API for your Minecraft version too.
- **NeoForge** supports Minecraft 1.20.2 through 26.4.1. You only need NeoForge and Bigger Boats.

For Minecraft 26.4.1, use Bigger Boats 1.2.1 on either loader.

Players can join and ride with a vanilla client. Installing Bigger Boats on the client is optional. With three or more riders, it spaces them along the boat and stretches the model to fit. Boats with one or two riders keep their vanilla look.

## Set up six seats

Start the server once to create `config/bigger-boats.properties`. Set `maxPassengers=6` and restart the server. In single-player, open a world once to create the file, then close and reopen the world after editing it. Existing settings carry over when you update.

## Feedback and feature requests

Missing a Minecraft version or have an idea for Bigger Boats? [Open a GitHub issue](https://github.com/ThatMasonGuy/minecraft-bigger-boats/issues/new) and include your Minecraft version and loader.

## Live Update Record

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
