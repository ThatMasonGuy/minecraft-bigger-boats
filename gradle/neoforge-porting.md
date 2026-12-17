# Adding NeoForge alongside Fabric

Use this guide with [issue #7](https://github.com/ThatMasonGuy/minecraft-bigger-boats/issues/7).
The first target is Java 21 and Minecraft 1.21.1. The released Fabric
profiles remain independent. Keep new targets outside the upload matrix
until their packaged jars pass the required tests.

## Start with a behavior that can fail

For Bigger Boats, configure six seats on a dedicated server. Connect six
unmodified clients at once. Confirm they stay aboard one vanilla boat,
reject a seventh rider, then vacate and reuse a seat. A successful title
screen or six server-created entities alone cannot establish that result.

When adapting another mod, write down its equivalent user-visible check
first. Identify any new registries, custom packets or client resources
before promising that an unmodified client can join. Bigger Boats uses
vanilla entities and their existing passenger synchronization.

## Separate the loader boundary

1. Inventory loader imports, mod metadata, resource expansion, launch
   tasks and publication assumptions. For example, search for
   `net.fabricmc`, `fabric.mod.json`, `fabric.addMods` and `fabric-api`.
2. Put code with no loader dependencies in a shared source directory.
   Here `src/common/java` contains the configuration parser, seat math and
   `BiggerBoats.serverStarting(Path)`. Each loader compiles these sources
   into its own jar. No extra library is required at runtime.
3. Keep loader callbacks small. Fabric's `BiggerBoatsFabric` gets the config
   directory from Fabric Loader at `SERVER_STARTING`. Call the same shared
   method at logical server start on every loader. This covers dedicated
   servers and reopening an integrated world. A client joining someone
   else's server should never supply the seat limit.
4. Group vanilla mixins by Minecraft API and method descriptors. Start by
   sharing the existing overlay. Prove it with the packaged jar on the
   target loader before splitting sources. For 1.21.1 the relevant group
   is `src/compat/1.20-1.21.1`.

## Protect the working Fabric build

Run from the repository root with JDKs 17, 21 and 25 available.

```powershell
.\gradlew.bat buildAllVersions --no-daemon --console=plain
.\gradlew.bat smokeTestSelected "-Pbiggerboats_smoke_profiles=1.20-1.21.1" "-Pbiggerboats_smoke_game_versions=1.21.1" "-Pbiggerboats_smoke_max_passengers=6" --no-daemon --console=plain
```

The first command covers the released profiles. The second checks the
packaged Fabric jar on the same game version as the prototype. See the
[smoke guide](smoke-tests.md) for what each marker proves.
