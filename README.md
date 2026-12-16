# Bigger Boats

Set how many riders fit in a vanilla Minecraft boat. Bigger Boats is a Fabric
mod for Minecraft Java `1.20` and newer. Boats seat four by default. Starting
with Bigger Boats `1.1.0`, you can choose a limit from one to eight.

The mod is primarily server-side. Install it on a Fabric server and unmodded
clients can still join and ride. Installing the same jar on the client improves
the visual experience by spacing the extra passengers and stretching the boat
model when three or more passengers are aboard.

## Downloads

- **Bigger Boats:** [Modrinth](https://modrinth.com/mod/bigger-boats/versions) · [CurseForge](https://www.curseforge.com/minecraft/mc-mods/bigger-boats/files)

Choose the Fabric file for your exact Minecraft Java Edition version. Stable `26.3` and `26.4` are supported.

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

## Compatibility Notes

The current version targets the same multi-version profile pipeline as the
donor Lifetime Stat Tracker repo:

- `1.20-1.20.4`
- `1.20.5-1.21.10`
- `1.21.11`
- `26.1-26.1.2`
- `26.2`
- `26.3-snapshot-1`
- Stable `26.3` and `26.4`

Minecraft's boat classes moved across these ranges, so Bigger Boats uses small
compatibility overlays for the different package layouts. See
`COMPATIBILITY.md` for details.

## Build

```powershell
.\gradlew.bat build --no-daemon --console=plain
.\gradlew.bat buildAllVersions --no-daemon --console=plain
```

Focused profile build:

```powershell
.\gradlew.bat build "-Pminecraft_version_profile=1.21.11" --no-daemon --console=plain
```

Full validation, including client and dedicated-server smoke launches:

```powershell
.\gradlew.bat ciValidation --no-daemon --console=plain
```
