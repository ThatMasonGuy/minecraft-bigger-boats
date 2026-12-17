# Compatibility

The four Fabric jars cover 25 stable Minecraft versions. Each packaged jar
must pass both client and dedicated-server checks on every listed version.

## Supported Release Profiles

| Profile | Compile anchor | Runtime versions | Compat group |
| --- | --- | --- | --- |
| `1.20-1.21.1` | `1.20` | `1.20` through `1.21.1` | `1.20-1.21.1` |
| `1.21.2-1.21.8` | `1.21.8` | `1.21.2` through `1.21.8` | `1.21.2-1.21.8` |
| `1.21.9-1.21.11` | `1.21.11` | `1.21.9` through `1.21.11` | `1.21.9-1.21.11` |
| `26.1-26.4` | `26.1.2` | `26.1`, `26.1.1`, `26.1.2`, `26.2`, `26.3`, `26.4` | `26.x` |

## Drift Surfaces

- Through 1.21.1, `Boat` and `BoatRenderer` handle passengers and rendering
  directly. Modifying the horizontal move in `positionRider` preserves vanilla
  rotation and the different rider height calculations introduced in 1.20.2.
- From 1.21.2 through 1.21.8, `AbstractBoat` supplies passenger attachments
  and `AbstractBoatRenderer.render` consumes a `BoatRenderState`.
- From 1.21.9 through 1.21.11, the renderer uses `submit` and the level
  accessor changed. The package move to `vehicle.boat` in 1.21.11 keeps
  the same intermediary names. The 1.21.10 and 1.21.11 builds produced
  identical remapped class files.
- The `26.x` lane uses Java 25 and unobfuscated Minecraft. The 1.1.0
  builds contained identical classes across the minor versions. A copy of
  the 26.1.2 jar with exact stable version metadata passed on all six and
  Fabric rejected 26.3 Snapshot 1. Use one release jar with the Fabric API
  and Loader chosen by each exact runtime profile. The published 1.1.1
  jar passed all six client and dedicated-server pairs in
  [run 49742560259](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/49742560259).

## NeoForge prototype

The [NeoForge 1.21.1 build](gradle/neoforge-porting.md) is a local
prototype with a separate jar. It compiles the `1.20-1.21.1` vanilla
mixins against NeoForge 21.1.268 using Java 21. The overlay's directory
name describes source reuse. The NeoForge metadata only allows 1.21.1.
With seven stock clients connected, six rode together. The seventh could
board after the driver left and control passed to the second player.
See the [test evidence](gradle/neoforge-porting.md#recorded-result-on-2026-12-17).
No other NeoForge versions or publishing profiles are enabled.

## Server-Only Contract

The server-side mod must:

- load `config/bigger-boats.properties` on each dedicated or integrated server
  start and enforce `maxPassengers` from 1 to 8, with 4 as the default
- avoid adding new entities, items, recipes, or blocks
- keep the first rider as the controlling passenger
- run without loading client-only classes

Unmodded clients are expected to receive the server passenger list, but their
local renderer remains vanilla. Visual overlap is acceptable in server-only
mode.

## Optional Client Contract

The client-side mod may:

- preserve exact vanilla positions for one or two passengers
- space three or more passengers along the boat length
- scale the rendered model using the live passenger count, independently of
  any local server configuration
- shrink the rendered model when passengers leave

The client-side mod must not be required for server join compatibility.
