# Compatibility

Stable Minecraft 26.3 and 26.4 passed exact packaged client and dedicated-server validation on 2026-12-11. Promoted 26.3,26.4 to supported release profiles for 1.0.2; release files are now available on Modrinth and CurseForge ([downloads](README.md#downloads)). Evidence: 26.3: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702; 26.4: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702.

Scope: Bigger Boats source compatibility from Minecraft `1.20` onward using the
same version-profile model as Lifetime Stat Tracker.

## Supported Release Profiles

| Profile | Compile anchor | Runtime versions | Compat group |
| --- | --- | --- | --- |
| `1.20-1.20.4` | `1.20` | `1.20` through `1.20.4` | `1.20-1.20.4` |
| `1.20.5-1.21.10` | `1.21.10` | `1.20.5` through `1.21.10` | `1.20.5-1.21.10` |
| `1.21.11` | `1.21.11` | `1.21.11` | `1.21.11` |
| `26.1-26.1.2` | `26.1.2` | `26.1` through `26.1.2` | `26.x` |
| `26.2` | `26.2` | `26.2` | `26.x` |
| `26.3-snapshot-1` | `26.3-snapshot-1` | `26.3-snapshot-1` | `26.x` |

| `26.3` | `26.3` | `26.3` | `26.x` |
| `26.4` | `26.4` | `26.4` | `26.x` |

Both profiles passed packaged client and functional server checks.

## Drift Surfaces

- `1.20.x` uses `net.minecraft.world.entity.vehicle.Boat` directly.
- `1.20.5-1.21.10` uses
  `net.minecraft.world.entity.vehicle.AbstractBoat`.
- `1.21.11+` uses
  `net.minecraft.world.entity.vehicle.boat.AbstractBoat`.
- Newer clients use render states through
  `net.minecraft.client.renderer.entity.AbstractBoatRenderer`; `1.20.x` renders
  directly through `BoatRenderer#render`.
- The `26.x` lane changes some renderer package names, uses the non-remap
  build lane inherited from the donor pipeline, and now publishes separate
  profile jars for each current 26.x minor line because Fabric API advertises
  separate Minecraft dependency predicates for `26.1`, `26.2`, and `26.3`.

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
