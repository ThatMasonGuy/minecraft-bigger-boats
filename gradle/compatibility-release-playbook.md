# Compatibility Release Playbook

This repo follows the compatibility-group release model copied from Lifetime
Stat Tracker.

## Profile Rule

Each supported profile should produce one jar from one compile anchor, list the
exact Minecraft versions that jar is intended to support, and pass live smoke
testing before publishing.

Treat each loader independently. The [NeoForge guide](neoforge-porting.md)
shows how to share sources while using just two different build anchors
for 24 games. The [Forge guide](forge-porting.md) covers three anchors
and a different set of 24 games. Check each manifest separately.

## Bigger Boats Drift Points

- Through 1.21.1, `Boat` and `BoatRenderer` handle the entity directly.
- 1.21.2 through 1.21.8 use `AbstractBoat` and render a boat state.
- 1.21.9 through 1.21.11 submit a boat render state. The package move in
  1.21.11 preserves the intermediary targets.
- Compile the stable 26.x jar on 26.1.2 and select each runtime's Fabric API
  separately. Use exact Fabric version alternatives to exclude snapshots.
  A new Fabric API build alone does not require another Bigger Boats jar.

## Promotion Rule

Do not call a profile publish-ready until:

- The profile passes Fabric `buildRelease`, the [NeoForge build](neoforge-porting.md#produce-release-jars) or the [Forge build](forge-porting.md#release-builds)
- packaged metadata verifies the Bigger Boats id, icon, licenses, and mixins
- Fabric client and server smoke print `BIGGERBOATS_SMOKE_TEST_PASS`
  and `BIGGERBOATS_SERVER_SMOKE_TEST_PASS` respectively
- NeoForge installed checks print `BIGGERBOATS_NEOFORGE_CLIENT_PASS`
  and `BIGGERBOATS_NEOFORGE_SERVER_PASS` for every pin in the report
- Forge checks print `BIGGERBOATS_FORGE_RUNTIME`, then the matching
  `BIGGERBOATS_FORGE_CLIENT_PASS` or `BIGGERBOATS_FORGE_SERVER_PASS`
  for each game and side with matching report and log digests
- server checks print `BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS` on every version
- neither launcher reports a missing Bigger Boats mixin target
- release notes exist for the active `mod_version`
- both store plans name only the tested versions, the correct loader and
  the same SHA-512, with a required Fabric API relation only on Fabric

See the [release guide](modrinth-publishing.md) for dry runs, verification
and retrying a single storefront.
