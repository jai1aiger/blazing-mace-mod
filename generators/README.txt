# Mace 3D Model Variants

## Available Variants

| Variant | File | Texture | Description |
|---------|------|---------|-------------|
| Original | `mace.json` / `mace_embedded.json` | `mace.png` | Original Better 3D Mace by fabiales20 |
| Fire | `mace_flame.json` | `mace_flame.png` | Flame/Fire - orange, red, yellow |
| Water | `mace_water.json` | `mace_water.png` | Water - blue, teal |
| Lightning | `mace_lightning.json` | `mace_lightning.png` | Lightning/Plasma - electric blue, white hot |
| Flame | `mace_flame.json` | `mace_flame.png` | Flame/Fire - orange, red, yellow |
| Fire Blaze | `mace_fire_blaze.json` | `mace_flame.png` + `mace_fire_hit.png` | Fire mace with blazing hit effect |
| Void | (pending) | (pending) | Void - awaiting color clarification |

## Animated Textures

| File | Description |
|------|-------------|
| `mace_lightning_animated.png` | 16x64, 4 frames, plasma blue lightning |
| `mace_lightning_animated.png.mcmeta` | Animation config (frametime: 2) |
| `mace_fire_hit.png` | 16x96, 6 frames, blazing hit effect |
| `mace_fire_hit.png.mcmeta` | Animation config (frametime: 3) |

## Node.js Scripts

```bash
cd D:\.kilo\mace-blockbench
node generate-flame-mace.js      # fire variant
node generate-lightning-mace.js  # lightning/plasma variant
node generate-fire-blaze-mace.js # fire with blazing hit effect
```

## How to open in Blockbench

1. Open **Blockbench** (https://www.blockbench.net/).
2. Click **File → Open Model** (or drag-and-drop the JSON file).
3. Texture is embedded as base64, so it should display automatically.
4. If texture doesn't load: drag the corresponding `.png` into the Blockbench texture panel.

## How to use blazing hit effect in Minecraft

1. Place `mace_fire_hit.png` and `mace_fire_hit.png.mcmeta` in your resource pack's textures folder
2. Reference `mace_fire_hit` as texture slot #2 in your item model
3. The animated blazing effect plays when the mace hits a target

## Notes
- Model credit: "Made with Blockbench" (by fabiales20)
- Original source: Better 3D Mace v1.3 from CurseForge
- Pack format: 34 (Minecraft 1.21+)