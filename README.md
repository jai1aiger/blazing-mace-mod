# Blazing Mace Mod

Minecraft 26.2 Fabric mod and companion Flame Mace resource pack / datapack adding a fiery mace variant with flame particles, fire resistance handling, and custom item textures.

## Structure

- src/main/java/: Fabric mod entrypoint, client entrypoint, and BlazingMaceMod gameplay logic.
- datapack_and_resourcepack/: Minecraft resource pack models/textures and datapack functions, tags, and advancements.
- generators/: Node.js scripts used to procedurally generate flame and fire blast textures.
- bettermace_pack/: Companion BetterMace resource pack layout.
- scripts/: Python compilation and modpack assembly scripts.

## Building

Check scripts/build_and_deploy_v3.py and scripts/package_zero_mixin_jar.py for the exact javac and Fabric jar packaging steps.
