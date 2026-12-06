# Infernal Blazing Mace — Fabric 26.2 Modpack & Weapon System

![8K Crafting & Mechanics Showcase](file:///C:/Users/pedin/.gemini/antigravity/brain/870b5e3c-170f-4157-a633-b699e55c2cd5/blazing_mace_crafting_showcase_8k.png)

## 1. 3×3 Shaped Crafting Recipe

The Infernal Blazing Mace is forged in a standard Crafting Table by encasing a heavy Mace with 8 Blaze Rods:

| Grid Slot | Item Required | Item Tag / ID | Description |
| :---: | :---: | :---: | :--- |
| **Top Left (0,0)** | Blaze Rod | `minecraft:blaze_rod` | Elemental fire conduit |
| **Top Center (0,1)** | Blaze Rod | `minecraft:blaze_rod` | Top crown reinforcement |
| **Top Right (0,2)** | Blaze Rod | `minecraft:blaze_rod` | Elemental fire conduit |
| **Middle Left (1,0)** | Blaze Rod | `minecraft:blaze_rod` | Lateral strike casing |
| **Center (1,1)** | **MACE** | `minecraft:mace` | **Heavy Core Vanilla Mace (Center)** |
| **Middle Right (1,2)** | Blaze Rod | `minecraft:blaze_rod` | Lateral strike casing |
| **Bottom Left (2,0)** | Blaze Rod | `minecraft:blaze_rod` | Pommel thermal guard |
| **Bottom Center (2,1)** | Blaze Rod | `minecraft:blaze_rod` | Handle grip encasement |
| **Bottom Right (2,2)** | Blaze Rod | `minecraft:blaze_rod` | Pommel thermal guard |
| **OUTPUT** | **Infernal Blazing Mace** | `modpack:blazing_mace` | **Legendary 3D Weapon with Fire Effects** |

```
[ Blaze Rod ]  [ Blaze Rod ]  [ Blaze Rod ]
[ Blaze Rod ]  [   MACE    ]  [ Blaze Rod ]   ==>   [ Infernal Blazing Mace ]
[ Blaze Rod ]  [ Blaze Rod ]  [ Blaze Rod ]
```

---

## 2. In-Game Mechanics & Visual Effects

```mermaid
graph TD
    Attack{"Player Action"}
    Attack -->|"Fall > 1.5 Blocks (Smash)"| SmashEffect["Fiery Smash Shockwave (6-Block Radius)"]
    Attack -->|"Normal Melee Hit"| HitEffect["Inferno Strike (12s Target Fire + Self Fire Res)"]
    Attack -->|"Right-Click"| Fireball["Hurl Explosive Fireball (1.5s Cooldown)"]
    Attack -->|"Held in Hand / Offhand"| Aura["Fire Wielder Aura (Permanent Lava / Fire Immunity)"]

    SmashEffect --> Eruption["120 Flames + Lava + Explosion Emitter + Ground Pound Audio"]
    HitEffect --> BlazeBurn["Direct +6 Fire Damage & Ignite"]
    Fireball --> GhastAudio["High-Velocity Projectile & Ghast Shoot Sound"]
    Aura --> AmbientEmbers["Swimming in Lava & Ambient Ember Sparks"]
```

### 1. Fiery Smash Shockwave (AoE Crater)
* **Trigger:** The player falls from a height $> 1.5$ blocks and hits any entity with a smash attack.
* **Effect:**
  * Spawns an explosive shockwave across a **6-block radius** around the impact point.
  * Emits 120 `minecraft:flame`, 40 `minecraft:lava`, and 2 `minecraft:explosion_emitter` particles.
  * Knocks back and launches all surrounding hostile/neutral entities upward and outward.
  * Ignites all caught mobs for **15 seconds** ($300\text{ ticks}$) and inflicts $+10$ bonus explosive damage.
  * Plays combined audio: `item.mace.smash_ground_heavy`, `entity.blaze.shoot`, and `entity.generic.explode`.

### 2. Inferno Strike (On-Hit Melee)
* **Trigger:** Standard left-click melee hit against any living entity.
* **Effect:**
  * Ignites the target for **12 seconds** ($240\text{ ticks}$).
  * Inflicts $+6$ bonus elemental fire damage.
  * Spawns a burst of 25 flame particles and plays `entity.blaze.shoot`.
  * Grants the player temporary **Fire Resistance** ($200\text{ ticks}$).

### 3. Right-Click Fireball Discharge
* **Trigger:** Right-clicking while wielding the Blazing Mace.
* **Effect:**
  * Hurls a high-velocity `SmallFireball` directly along the player's crosshair vector.
  * Explodes on contact with entities or blocks, igniting the surrounding area.
  * Internal cooldown: **1.5 seconds** ($30\text{ ticks}$) to prevent spamming.
  * Plays `entity.ghast.shoot` and `entity.blaze.shoot`.

### 4. Fire Wielder Aura (Passive Immunity)
* **Trigger:** Held in either the main hand or the off-hand.
* **Effect:**
  * Grants permanent `minecraft:fire_resistance`, enabling the player to walk on fire and swim freely in lava.
  * Protects the wielder from their own smash attack eruptions.

---

## 3. Modpack Deliverable Files

| Deliverable Name | File Type | Compatibility | Target Use Case |
| :--- | :--- | :--- | :--- |
| [blazing_mace_mod-fabric-26.2-1.0.0.jar](file:///c:/Users/pedin/Downloads/Image%20gen/blazing_mace_mod-fabric-26.2-1.0.0.jar) | Standalone Fabric Mod JAR | Fabric $\ge 0.16.0$ (MC 26.2) | Standalone mod file for `.minecraft/mods/` with compiled Java 25 class files, Mixin hooks, 3D model, and textures. |
| [Blazing_Mace_Modpack.mrpack](file:///c:/Users/pedin/Downloads/Image%20gen/Blazing_Mace_Modpack.mrpack) | Modrinth Modpack Format | Prism / Modrinth / CurseForge | One-click drag-and-drop import for third-party launchers containing 19 performance mods and shaders. |
| [Blazing_Mace_Mod_Direct_To_Minecraft.zip](file:///c:/Users/pedin/Downloads/Image%20gen/Blazing_Mace_Mod_Direct_To_Minecraft.zip) | Drop-in `.minecraft` ZIP | Fabric Loader 0.19.5-26.2 | Direct extraction archive mirroring `%APPDATA%\.minecraft` folders (`mods/`, `kubejs/`, `datapacks/`, `config/`). |
| [Blazing_Mace_Modpack.zip](file:///c:/Users/pedin/Downloads/Image%20gen/Blazing_Mace_Modpack.zip) | Complete Installer Bundle | Windows 1-Click Installer | Includes `install_blazing_mace_mod.bat` script and `fabric-installer-1.0.1.jar`. |
| [blazing_mace_crafting_showcase_8k.png](file:///c:/Users/pedin/Downloads/Image%20gen/blazing_mace_crafting_showcase_8k.png) | 8K UHD Image (7680 × 4320) | 16:9 Widescreen | Ultra-sharp visual reference sheet showing the 3x3 crafting grid, 3D model, and mechanics. |

---

## 4. Installation & Launch Instructions

### Option A: 1-Click Batch Installer
1. Extract [Blazing_Mace_Modpack.zip](file:///c:/Users/pedin/Downloads/Image%20gen/Blazing_Mace_Modpack.zip).
2. Double-click `install_blazing_mace_mod.bat`.
3. Launch Minecraft with the **`fabric-loader-0.19.5-26.2`** profile.

### Option B: Modrinth / Prism Launcher
1. Open Prism Launcher or Modrinth App.
2. Drag and drop [Blazing_Mace_Modpack.mrpack](file:///c:/Users/pedin/Downloads/Image%20gen/Blazing_Mace_Modpack.mrpack) into the launcher window.
3. Launch instance.

### Option C: Manual Drop-in
1. Extract [Blazing_Mace_Mod_Direct_To_Minecraft.zip](file:///c:/Users/pedin/Downloads/Image%20gen/Blazing_Mace_Mod_Direct_To_Minecraft.zip) directly into `%APPDATA%\.minecraft`.
2. Start the game.
