# Bigger Boats

Set how many riders fit in a vanilla Minecraft boat. Bigger Boats targets
Minecraft Java on Fabric, NeoForge and Forge. Boats seat four by default. Starting
with Bigger Boats `1.1.0`, you can choose a limit from one to eight.

The mod is primarily server-side. Install it on the server and unmodded
clients can still join and ride. Installing the same jar on the client improves
the visual experience by spacing the extra passengers and stretching the boat
model when three or more passengers are aboard.

## Downloads

- **Bigger Boats** [Modrinth](https://modrinth.com/mod/bigger-boats/versions) · [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files)

Forge support is in **1.3.0**, currently in testing. The links above still
point to published builds. For Fabric or NeoForge on 26.4.1, use [Bigger Boats 1.2.1](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.2.1).
It covers Fabric 26.1 through 26.4.1 and NeoForge 1.21.2 through 26.4.1.
For the four earlier Fabric and NeoForge ranges, use [1.2.0](https://github.com/ThatMasonGuy/minecraft-bigger-boats/releases/tag/v1.2.0).
Install one jar for your loader. Existing settings carry over.

- **Fabric** requires a matching [Fabric API](https://modrinth.com/mod/fabric-api) build.
- **NeoForge** needs the matching NeoForge loader. No Fabric API is needed.
- **Forge** needs the matching Forge loader. Choose the Forge jar, even
  where the NeoForge file lists the same Minecraft version. Forge has
  no builds for Minecraft 1.20.5 or 1.21.2.

## Install Modes

### Server Only

- Required for gameplay on multiplayer servers.
- The server sets the passenger limit for everyone.
- Does not add recipes, items, blocks, or custom boat entities.
- Vanilla clients can connect, but extra riders may overlap visually because the
  vanilla client still renders two-seat boat geometry.

### Optional Client

- Keeps one- and two-passenger boats visually vanilla.
- Spaces three or more riders along the boat and stretches the model to fit.
- Shrinks the rendered boat back to normal when passengers leave.

## Configure the passenger limit

Start the server once to create `config/bigger-boats.properties`. To seat six
riders, change the line in that file to

```properties
maxPassengers=6
```

Use a whole number from **1 to 8**. The driver and any mobs aboard count
toward the limit. Restart the server to apply changes. In single-player, open
a world once to generate the file in your instance's `config` directory, then
close and reopen the world after edits. The setting applies to every world
hosted by that instance.

If the file is missing, Bigger Boats creates it with `maxPassengers=4`. If the
file cannot be read or the setting is missing or invalid, it logs a warning
and uses four without overwriting your file. Players joining a server need no
local configuration. The optional client mod follows the actual rider count.

## Behavior

- Normal boats remain normal with one or two riders.
- At the limit, another rider can board once someone gets out.
- The first passenger remains the controlling passenger, matching vanilla boat
  behavior.
- The implementation changes vanilla boat behavior in place; it does not create
  a separate bigger boat item.

## Choose your download

| Loader | Minecraft ranges (one jar per range) |
| --- | --- |
| Fabric | `1.20-1.21.1`, `1.21.2-1.21.8`, `1.21.9-1.21.11`, `26.1-26.4.1` |
| NeoForge | `1.20.2-1.21.1`, `1.21.2-26.4.1` |
| Forge (1.3.0) | `1.20-1.20.4`, `1.20.6-1.21.1`, `1.21.3-26.4.1` |

For example, on Minecraft 1.21.8 use `1.21.2-1.21.8` for Fabric,
`1.21.2-26.4.1` for NeoForge or `1.21.3-26.4.1` for Forge. See the [compatibility table](COMPATIBILITY.md)
for the exact versions. The [26.3 Snapshot 1 build](https://modrinth.com/mod/bigger-boats/version/xwaEJ0LW)
remains available on 1.1.0.

## Publishing

The [release guide](gradle/modrinth-publishing.md) covers the guarded
GitHub Actions workflow, both storefronts and partial upload recovery.
Use the separate [store listing guide](gradle/modrinth-project-pages.md#sync-the-listings)
to check the public descriptions from the terminal or GitHub Actions.

## Build

The push and PR workflow builds four Fabric jars, both NeoForge jars and
one representative Forge jar. The guarded workflow checks all nine.
See the [Forge build and test guide](gradle/forge-porting.md) and
[NeoForge build and test guide](gradle/neoforge-porting.md#produce-release-jars).
The following commands build Fabric.

```powershell
.\gradlew.bat build --no-daemon --console=plain
.\gradlew.bat buildAllVersions --no-daemon --console=plain
```

Focused profile build:

```powershell
.\gradlew.bat build "-Pminecraft_version_profile=1.21.11" --no-daemon --console=plain
```

Run the full Fabric client and dedicated-server validation with

```powershell
.\gradlew.bat ciValidation --no-daemon --console=plain
```
