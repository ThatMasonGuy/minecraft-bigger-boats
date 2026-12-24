# Compatibility

Bigger Boats 1.3.0 supports 26 stable games with four Fabric jars, 24 with
two NeoForge jars and 24 with three Forge jars. The two 24-game sets
differ. See the [nine published files](gradle/modrinth-publishing.md#publish-history)
and [verification record](gradle/verification/1.3.0-release.json).

## Fabric release profiles

| Profile | Compile anchor | Runtime versions | Compat group |
| --- | --- | --- | --- |
| `1.20-1.21.1` | `1.20` | `1.20` through `1.21.1` | `1.20-1.21.1` |
| `1.21.2-1.21.8` | `1.21.8` | `1.21.2` through `1.21.8` | `1.21.2-1.21.8` |
| `1.21.9-1.21.11` | `1.21.11` | `1.21.9` through `1.21.11` | `1.21.9-1.21.11` |
| `26.1-26.4.1` | `26.1.2` | `26.1`, `26.1.1`, `26.1.2`, `26.2`, `26.3`, `26.4`, `26.4.1` | `26.x` |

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
  and Loader chosen by each exact runtime profile. The published 1.2.1
  jar passed all seven client and dedicated-server pairs in
  [run 50204753150](https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/50204753150).

## NeoForge release profiles

The [NeoForge profiles](modules/neoforge/profiles.json) have their own
anchors and pins. The [guarded workflow](gradle/modrinth-publishing.md#choose-files-by-loader)
uses the `neoforge-` prefix for these jars. NeoForge support starts with
Bigger Boats 1.2.0. For 1.20 and 1.20.1 use Fabric or the new Forge build.

| Jar range | Anchor | Exact Minecraft versions |
| --- | --- | --- |
| `1.20.2-1.21.1` | 1.21.1 | 1.20.2, 1.20.3, 1.20.4, 1.20.5, 1.20.6, 1.21, 1.21.1 |
| `1.21.2-26.4.1` | 1.21.8 | 1.21.2, 1.21.3, 1.21.4, 1.21.5, 1.21.6, 1.21.7, 1.21.8, 1.21.9, 1.21.10, 1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3, 26.4, 26.4.1 |

The first jar uses the shared direct boat mixins. On 1.21.2 the old
capacity injection failed on `Boat`. The second jar selects the installed
`AbstractBoat` package and accepts exactly one of the three known
render-state descriptors. See the [porting guide](gradle/neoforge-porting.md)
for the negative probe and the [runtime checks](gradle/smoke-tests.md#neoforge-candidates)
for beta-only pins and test scope.

The [vanilla multiplayer results](gradle/smoke-tests.md#vanilla-multiplayer)
cover six riders and a seventh client attempting to board. These tests
are separate from the installed client and server checks on every version.

## Forge release profiles

Forge support starts in 1.3.0. The [profiles](modules/forge/profiles.json)
pin a separate Forge installation per game. Use the prefix `forge-` for
the release workflow only. The [build guide](gradle/forge-porting.md)
explains the class mappings, failed boundary probes and installed tests.

| Jar range | Anchor | Exact Minecraft versions |
| --- | --- | --- |
| `1.20-1.20.4` | 1.20.4 | 1.20, 1.20.1, 1.20.2, 1.20.3, 1.20.4 |
| `1.20.6-1.21.1` | 1.21.1 | 1.20.6, 1.21, 1.21.1 |
| `1.21.3-26.4.1` | 1.21.8 | 1.21.3, 1.21.4, 1.21.5, 1.21.6, 1.21.7, 1.21.8, 1.21.9, 1.21.10, 1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3, 26.4, 26.4.1 |

The [Forge index](https://files.minecraftforge.net/net/minecraftforge/forge/)
and Maven metadata have no builds for 1.20.5 or 1.21.2. Fabric and
NeoForge cover those games. Only stable Minecraft releases are included.
Every Forge game uses the server and client checks. The multiplayer test
with connected vanilla and enhanced clients covers 1.21.1 only.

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
