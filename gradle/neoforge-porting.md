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

## Add a second build without changing the release matrix

The [NeoForge build](../modules/neoforge/build.gradle) uses the repository
wrapper with its own settings. Gradle's `-p` selects the project before
plugin resolution. This keeps ModDevGradle away from Loom and lets
Fabric-only CI run without downloading NeoForge. The separate build reads
the existing group, artifact base name and version from the root properties.
Its `-prototype` suffix and separate output directory keep the jar out of
the public release process.

| Input | Choice for the first prototype |
| --- | --- |
| Tooling | Java 21, ModDevGradle 2.0.150, NeoForge 21.1.268 |
| Supported by the prototype metadata | Minecraft 1.21.1 and the exact NeoForge build above |
| Entry point | `@Mod("biggerboats")` in `BiggerBoatsNeoForge` |
| Server lifecycle | `ServerStartingEvent` on `NeoForge.EVENT_BUS` with `FMLPaths.CONFIGDIR.get()` |
| Shared configuration | `config/bigger-boats.properties` on both loaders |
| Resources | [NeoForge TOML](../modules/neoforge/src/main/resources/META-INF/neoforge.mods.toml), the two existing mixin configs and the icon |

Use the [1.21.1 MDK](https://github.com/NeoForgeMDKs/MDK-1.21.1-ModDevGradle)
and [mod file reference](https://docs.neoforged.net/docs/1.21.1/gettingstarted/modfiles/)
for loader details. NeoForge IDs cannot contain hyphens. Keep existing
config filenames independent of the new loader ID. For mods with saved
registries, audit resource namespaces before choosing a different ID.
Both mixin configs are registered via `[[mixins]]`. Only the `client` list
references the renderer so dedicated servers can load the same jar.

From the repository root, run

```powershell
.\gradlew.bat -p modules/neoforge clean build --no-daemon --console=plain
```

The build runs the shared JUnit tests and checks the actual contents of
`modules/neoforge/build/libs/`. The prototype contains exactly the shared
classes, one NeoForge entry point and two mixins. A Fabric entry point,
test class, missing resource or unresolved metadata token fails the check.
Standalone JUnit does not inherit the game runtime's SLF4J provider. Keep
the logging test dependency scoped to `testRuntimeOnly`.

## Check the installed server first

1. In an empty disposable directory, use Java 21 and the
   [official installer](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/).
   Verify the installer checksum from that directory and run
   `java -jar neoforge-21.1.268-installer.jar --installServer`. Follow the
   [server setup](https://docs.neoforged.net/user/docs/server/) for the EULA.
2. Copy only the prototype jar into `mods/`. Set `server-ip=127.0.0.1` before
   starting the server. Use a fresh world. Never test in a live instance.
3. Start with `run.bat nogui` on Windows or `./run.sh nogui` on Linux.
   Wait for `Done`, confirm the startup log reports `maxPassengers=4` and
   check that the file was generated. Send `stop` and wait for shutdown.
4. Set `maxPassengers=6` and restart. Confirm the startup log reports six
   and the file is unchanged. Check the log for missing mixin targets and
   client class errors even if the server appears to start.
