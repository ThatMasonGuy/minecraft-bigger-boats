# Minecraft Version Profiles

Four Fabric release profiles cover 26 stable Minecraft versions. The exact
runtime profiles keep each game's Fabric Loader, API and Java settings.

Use [NeoForge profiles](../../modules/neoforge/profiles.json) and
[`-Pneo_profile`](../neoforge-porting.md#produce-release-jars) for the
two NeoForge builds. The properties in this directory are for Fabric.
Keep experimental NeoForge ranges out of the workflow by leaving
`release` unset or false. The [store selector](../modrinth-publishing.md#choose-files-by-loader)
adds `neoforge-` to the range. Gradle and the installed launcher take
the range alone.

Use the [Forge profiles](../../modules/forge/profiles.json) for the three
Forge builds. Set `"release": false` for any untested group. The selector
uses `forge-`, the build and launcher use the plain range. See the
[Forge guide](../forge-porting.md) for exact pins and Java targets.

## Goal

Build profiles keep one source tree while letting Gradle swap Minecraft,
Fabric Loader, Fabric API, Loom, Java, metadata, and optional compatibility
source overlays.

Profiles are release compatibility groups. A profile does not have to be one
exact Minecraft patch version; it can represent one compiled jar that is tested
and published for several compatible Minecraft versions.

Exact smoke runtime profiles, such as `1.20.1.properties`, are smoke-launch
inputs only. Do not add them to `supported_minecraft_version_profiles` unless
we intentionally decide to publish more jars.

## Profile Lists

`gradle.properties` currently has:

```properties
minecraft_version_profile=1.21.11
supported_minecraft_version_profiles=1.20-1.21.1,1.21.2-1.21.8,1.21.9-1.21.11,26.1-26.4.1
candidate_minecraft_version_profiles=
smoke_test_required_minecraft_version_profiles=1.20-1.21.1,1.21.2-1.21.8,1.21.9-1.21.11,26.1-26.4.1
```

The supported list controls build and publish planning. Live `ciValidation`
and `publishValidation` run client and dedicated-server checks on every
advertised version. The smoke-required list also checks recorded evidence.

The first three release groups correspond to direct rendering, render states
and render-state submission. The 1.20 jar targets Java 17 and also runs on
Java 21 for Minecraft 1.20.5 through 1.21.1. Exact runtime profiles choose
the JDK and Fabric API for the launched game. The `26.1-26.4.1` profile builds on
26.1.2 with `compat_group=26.x`. Keep separate smoke inputs for each
runtime, even when only its Fabric API dependency changes.

## Profile Fields

```properties
profile_id=1.21.2-1.21.8
minecraft_version=1.21.8
minecraft_dependency=>=1.21.2 <=1.21.8
modrinth_game_versions=1.21.2,1.21.3,1.21.4,1.21.5,1.21.6,1.21.7,1.21.8
compat_group=1.21.2-1.21.8
loader_version=0.18.4
loom_version=1.14-SNAPSHOT
fabric_api_version=0.136.1+1.21.8
java_version=21
unobfuscated_minecraft=false
```

- `profile_id` is the release output folder and Modrinth version suffix.
- `minecraft_version` is the compile anchor used by Loom and mappings.
- `minecraft_dependency` supplies the Fabric range. Set it to `exact` for
  the shared 26.x jar. Gradle emits one exact alternative for each label
  in `modrinth_game_versions` and checks the packaged JSON array. This
  excludes snapshots, intervening prereleases and untested patches.
- `modrinth_game_versions` is the exact set of game versions to publish for the
  jar after live smoke testing.
- `compat_group` selects any version-specific source overlay.
- `java_version` selects the Java compile release and generated Mixin
  compatibility level.
- `unobfuscated_minecraft=true` is expected only for the `26.x` lane.

## Commands

```powershell
.\gradlew.bat printVersionProfile
.\gradlew.bat listVersionProfiles
.\gradlew.bat build "-Pminecraft_version_profile=1.21.11"
.\gradlew.bat buildRelease
.\gradlew.bat buildAllVersions
.\gradlew.bat buildValidationVersions
.\gradlew.bat ciValidation
```

Focused smoke examples:

```powershell
.\gradlew.bat smokeTestSelectedClients "-Pbiggerboats_smoke_profiles=1.21.9-1.21.11" "-Pbiggerboats_smoke_game_versions=1.21.11"
.\gradlew.bat smokeTestSelectedServers "-Pbiggerboats_smoke_profiles=1.21.9-1.21.11" "-Pbiggerboats_smoke_game_versions=1.21.11"
```

## Compatibility Source Layout

```text
src/compat/<compat_group>/main/java/
src/compat/<compat_group>/main/resources/
src/compat/<compat_group>/client/java/
src/compat/<compat_group>/client/resources/
```

Both loader builds compile `src/common/java`. The root project's
`src/main/java` and `src/client/java` contain Fabric entry points and test
hooks. Keep Minecraft-specific code in the compatibility directories.
See the [NeoForge porting guide](../neoforge-porting.md).
