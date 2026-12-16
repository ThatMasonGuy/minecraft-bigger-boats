# Minecraft Version Profiles

Stable Minecraft 26.3 and 26.4 passed exact packaged client and dedicated-server validation on 2026-12-11. Promoted 26.3,26.4 to supported release profiles for 1.0.2; scoped publish validation and upload remain pending. Evidence: 26.3: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702; 26.4: https://github.com/ThatMasonGuy/minecraft-bigger-boats/actions/runs/48721567702.

This directory contains the multi-version profile metadata used by Gradle. The
profile model is copied from Lifetime Stat Tracker and adapted for Bigger
Boats.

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
supported_minecraft_version_profiles=1.20-1.21.1,1.21.2-1.21.8,1.21.9-1.21.11,26.1-26.1.2,26.2,26.3-snapshot-1,26.3,26.4
candidate_minecraft_version_profiles=
smoke_test_required_minecraft_version_profiles=26.3,26.4
```

The supported list controls build and publish planning. Live `ciValidation`
and `publishValidation` run client and dedicated-server checks on every
advertised version. The smoke-required list also checks recorded evidence.

The first three release groups correspond to direct rendering, render states
and render-state submission. The 1.20 jar targets Java 17 and also runs on
Java 21 for Minecraft 1.20.5 through 1.21.1. Exact runtime profiles choose
the JDK and Fabric API for the launched game. The five 26.x profiles share
`compat_group=26.x` with distinct Fabric API dependency predicates.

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
- `minecraft_dependency` is the Fabric Loader dependency range written into
  `fabric.mod.json`.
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

Keep shared behavior in `src/main/java` and `src/client/java`. Add compatibility
sources only for target-specific APIs that cannot compile across the intended
range.
