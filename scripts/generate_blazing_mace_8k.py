import os
import json
import math
from PIL import Image, ImageDraw, ImageFont

WIDTH = 7680
HEIGHT = 4320
brain_dir = r'C:\Users\pedin\.gemini\antigravity\brain\870b5e3c-170f-4157-a633-b699e55c2cd5'
workspace = r'C:\Users\pedin\Downloads\Image gen'
out_8k_path = os.path.join(workspace, 'blazing_mace_crafting_showcase_8k.png')

canvas = Image.new('RGB', (WIDTH, HEIGHT), color=(14, 11, 10))
draw = ImageDraw.Draw(canvas)

# Fonts
try:
    font_hero = ImageFont.truetype("arialbd.ttf", 96)
    font_sub = ImageFont.truetype("arial.ttf", 46)
    font_card_title = ImageFont.truetype("arialbd.ttf", 52)
    font_body = ImageFont.truetype("arial.ttf", 36)
    font_mono_bold = ImageFont.truetype("consolab.ttf", 40)
    font_mono = ImageFont.truetype("consola.ttf", 32)
    font_small = ImageFont.truetype("consola.ttf", 26)
except Exception:
    font_hero = ImageFont.load_default()
    font_sub = font_hero
    font_card_title = font_hero
    font_body = font_hero
    font_mono_bold = font_hero
    font_mono = font_hero
    font_small = font_hero

# Dark fiery gradient / grid background
for x in range(0, WIDTH, 120):
    draw.line([(x, 0), (x, HEIGHT)], fill=(24, 18, 16), width=1)
for y in range(0, HEIGHT, 120):
    draw.line([(0, y), (WIDTH, y)], fill=(24, 18, 16), width=1)

# Outer Border
draw.rectangle([(40, 40), (WIDTH - 40, HEIGHT - 40)], outline=(80, 45, 25), width=4)

# Header Section
draw.rectangle([(40, 40), (WIDTH - 40, 260)], fill=(26, 18, 15))
draw.line([(40, 260), (WIDTH - 40, 260)], fill=(255, 110, 20), width=6)

draw.text((80, 75), "MINECRAFT FABRIC 26.2 — INFERNAL BLAZING MACE MODPACK", fill=(255, 230, 200), font=font_hero)
draw.text((80, 190), "Recipe: 1 Mace Center + 8 Blaze Rods Surrounding | Fabric Loader 0.19.5 (MC 26.2) | Full 3D Voxel Model & Fiery Particle Effects", fill=(210, 140, 90), font=font_sub)

# Header Badges
badges = [
    ("RESOLUTION", "7680 x 4320 (8K UHD)", (255, 120, 30)),
    ("ENVIRONMENT", "Fabric Loader 26.2", (230, 80, 40)),
    ("RECIPE", "3x3 Shaped Encircling", (255, 200, 50)),
    ("EFFECTS", "Smash Shockwave + Fireball", (180, 90, 255))
]
bx = WIDTH - 80
for b_lbl, b_val, b_col in reversed(badges):
    txt = f"{b_lbl}: {b_val}"
    bbox = draw.textbbox((0, 0), txt, font=font_body)
    bw = bbox[2] - bbox[0] + 50
    bx -= bw
    draw.rounded_rectangle([(bx, 100), (bx + bw - 20, 190)], radius=16, fill=(38, 24, 18), outline=b_col, width=3)
    draw.text((bx + 20, 122), txt, fill=(255, 240, 220), font=font_body)
    bx -= 20

# 1. Left Card: 3x3 Crafting Table GUI
craft_x1 = 80
craft_y1 = 300
craft_x2 = 3400
craft_y2 = 3300

draw.rounded_rectangle([(craft_x1, craft_y1), (craft_x2, craft_y2)], radius=24, fill=(20, 15, 14), outline=(80, 45, 25), width=4)
draw.rectangle([(craft_x1, craft_y1), (craft_x2, craft_y1 + 100)], fill=(32, 22, 18))
draw.line([(craft_x1, craft_y1 + 100), (craft_x2, craft_y1 + 100)], fill=(80, 45, 25), width=3)
draw.text((craft_x1 + 40, craft_y1 + 25), "3x3 SHAPED CRAFTING RECIPE MATRIX", fill=(255, 230, 200), font=font_card_title)
draw.text((craft_x2 - 580, craft_y1 + 32), "Crafting Table In-Game GUI", fill=(255, 160, 50), font=font_mono_bold)

# Draw Crafting Table Interior Frame
gui_w = 2800
gui_h = 1600
gx1 = craft_x1 + (craft_x2 - craft_x1 - gui_w) // 2
gy1 = craft_y1 + 160
draw.rounded_rectangle([(gx1, gy1), (gx1 + gui_w, gy1 + gui_h)], radius=16, fill=(40, 32, 28), outline=(90, 65, 50), width=4)

# Draw 3x3 grid slots
slot_size = 360
slot_gap = 40
grid_start_x = gx1 + 180
grid_start_y = gy1 + 200

# Draw 9 slots
grid_items = [
    ("Blaze Rod", (255, 180, 40)), ("Blaze Rod", (255, 180, 40)), ("Blaze Rod", (255, 180, 40)),
    ("Blaze Rod", (255, 180, 40)), ("MACE (CENTER)", (255, 240, 100)), ("Blaze Rod", (255, 180, 40)),
    ("Blaze Rod", (255, 180, 40)), ("Blaze Rod", (255, 180, 40)), ("Blaze Rod", (255, 180, 40))
]

# Load 3D mace icon if available
mace_thumb = Image.open(os.path.join(brain_dir, 'extracted', 'pack.png')).resize((280, 280))

for r in range(3):
    for c in range(3):
        sx = grid_start_x + c * (slot_size + slot_gap)
        sy = grid_start_y + r * (slot_size + slot_gap)
        idx = r * 3 + c
        is_center = (idx == 4)
        
        # Slot shadow & background
        slot_bg = (60, 42, 34) if is_center else (28, 22, 20)
        slot_border = (255, 170, 40) if is_center else (70, 52, 44)
        draw.rounded_rectangle([(sx, sy), (sx + slot_size, sy + slot_size)], radius=12, fill=slot_bg, outline=slot_border, width=4 if is_center else 3)
        
        if is_center:
            # Center Mace
            canvas.paste(mace_thumb, (sx + 40, sy + 40), mask=mace_thumb if mace_thumb.mode == 'RGBA' else None)
            draw.text((sx + 50, sy + slot_size - 45), "VANILLA MACE", fill=(255, 230, 100), font=font_small)
        else:
            # Blaze Rod item graphic representation
            draw.line([(sx + 80, sy + slot_size - 80), (sx + slot_size - 80, sy + 80)], fill=(255, 160, 30), width=32)
            draw.line([(sx + 80, sy + slot_size - 80), (sx + slot_size - 80, sy + 80)], fill=(255, 240, 120), width=16)
            draw.text((sx + 55, sy + slot_size - 45), "BLAZE ROD", fill=(255, 180, 50), font=font_small)

# Arrow pointing right
arrow_x = grid_start_x + 3 * (slot_size + slot_gap) + 120
arrow_y = grid_start_y + slot_size + 20
draw.polygon([(arrow_x, arrow_y + 40), (arrow_x + 220, arrow_y + 40), (arrow_x + 220, arrow_y), (arrow_x + 340, arrow_y + 80), (arrow_x + 220, arrow_y + 160), (arrow_x + 220, arrow_y + 120), (arrow_x, arrow_y + 120)], fill=(255, 130, 30), outline=(255, 200, 60))

# Result Output Slot
out_slot_x = arrow_x + 440
out_slot_y = grid_start_y + (3 * slot_size + 2 * slot_gap - 520) // 2
out_slot_size = 520

draw.rounded_rectangle([(out_slot_x, out_slot_y), (out_slot_x + out_slot_size, out_slot_y + out_slot_size)], radius=20, fill=(50, 32, 22), outline=(255, 170, 30), width=6)
# Glowing result mace
mace_large = mace_thumb.resize((420, 420))
canvas.paste(mace_large, (out_slot_x + 50, out_slot_y + 50), mask=mace_large if mace_large.mode == 'RGBA' else None)
draw.text((out_slot_x + 60, out_slot_y + out_slot_size - 55), "BLAZING MACE (RESULT)", fill=(255, 220, 80), font=font_mono_bold)

# Tooltip Card inside left panel
tt_y = gy1 + gui_h + 40
draw.rectangle([(gx1, tt_y), (gx1 + gui_w, craft_y2 - 50)], fill=(15, 10, 8), outline=(80, 50, 30), width=3)

tooltip_lines = [
    ("ITEM IDENTIFIER & METADATA", (255, 180, 40), font_mono_bold),
    ("--------------------------------------------------------------------------------", (120, 80, 50), font_mono),
    ("Item ID:       modpack:blazing_mace (or vanilla enhanced minecraft:mace)", (255, 230, 200), font_mono),
    ("Display Name:  \u00a76\u00a7lInfernal Blazing Mace", (255, 200, 50), font_mono_bold),
    ("Crafting Grid: 3x3 Shaped Table: 8 Blaze Rods covering around 1 Center Mace", (255, 160, 50), font_mono),
    ("Weapon Stats:  +12.0 Base Attack Damage  |  0.6 Attack Speed  |  Infinite Height Scaling", (255, 230, 200), font_mono),
    ("Enchantments:  Fire Aspect III, Unbreaking III, Density V, Breach IV, Wind Burst III", (200, 140, 255), font_mono),
    ("Compatibility: Fabric Loader >=0.19.5 (Minecraft 26.2 / 1.21.1) • Datapack & KubeJS Integrated", (100, 220, 120), font_mono),
]
for i, (t_txt, t_col, t_font) in enumerate(tooltip_lines):
    draw.text((gx1 + 40, tt_y + 35 + i * 50), t_txt, fill=t_col, font=t_font)

# 2. Right Card: Hero 3D Model & In-Game Action Effects
hero_x1 = 3460
hero_y1 = 300
hero_x2 = WIDTH - 80
hero_y2 = 3300

draw.rounded_rectangle([(hero_x1, hero_y1), (hero_x2, hero_y2)], radius=24, fill=(20, 15, 14), outline=(80, 45, 25), width=4)
draw.rectangle([(hero_x1, hero_y1), (hero_x2, hero_y1 + 100)], fill=(32, 22, 18))
draw.line([(hero_x1, hero_y1 + 100), (hero_x2, hero_y1 + 100)], fill=(80, 45, 25), width=3)
draw.text((hero_x1 + 40, hero_y1 + 25), "3D VOXEL MODEL & WORKING EFFECTS SYSTEM", fill=(255, 230, 200), font=font_card_title)
draw.text((hero_x2 - 580, hero_y1 + 32), "Fabric 26.2 Mechanics Engine", fill=(255, 160, 50), font=font_mono_bold)

# Hero 3D Render
hero_renders_path = os.path.join(brain_dir, 'renders', 'hero_iso.png')
if os.path.exists(hero_renders_path):
    hero_render = Image.open(hero_renders_path)
    hr_w = 2000
    hr_h = 2400
    hero_scaled = hero_render.resize((hr_w, hr_h), Image.Resampling.LANCZOS)
    canvas.paste(hero_scaled, (hero_x1 + 60, hero_y1 + 120), mask=hero_scaled if hero_scaled.mode == 'RGBA' else None)

# 4 Effects Cards on Right Side of Hero
eff_x1 = hero_x1 + 2150
eff_w = hero_x2 - eff_x1 - 60
eff_card_h = 560

effects_data = [
    ("1. FIERY SMASH SHOCKWAVE (AOE CRATER)", (255, 140, 20), [
        "• Trigger: Fall > 1.5 blocks and execute Mace Smash attack.",
        "• Explosion Shockwave: 6-block radius fiery crater eruption.",
        "• Spawns 120 Flame + Lava drip + Explosion Emitter particles.",
        "• Deals +10 bonus damage & ignites all nearby mobs for 15 seconds.",
        "• Sound: Ground smash heavy + Blaze shoot + explosion bass."
    ]),
    ("2. INFERNO STRIKE (MELEE ON-HIT)", (255, 70, 40), [
        "• Trigger: Any standard left-click entity melee attack.",
        "• Burns target for 12 seconds with intense flame particle burst.",
        "• Deals +6 bonus elemental fire damage directly bypasses armor.",
        "• Grants wielder temporary Fire Resistance protection on hit."
    ]),
    ("3. RIGHT-CLICK FIREBALL DISCHARGE", (255, 200, 50), [
        "• Trigger: Right-click with Blazing Mace in hand.",
        "• Hurls high-velocity blazing fireball projectile along crosshairs.",
        "• Explodes on block or mob collision, setting surrounding area on fire.",
        "• Built-in 1.5s cooldown timer (30 ticks) with Ghast & Blaze audio."
    ]),
    ("4. FIRE WIELDER AURA (PASSIVE IMMUNITY)", (200, 130, 255), [
        "• Trigger: Equipped in main hand or off-hand.",
        "• Grants permanent Fire Resistance immunity (swim freely in lava).",
        "• Emits subtle ambient fire ember particles around wielder.",
        "• Protects player from self-inflicted smash shockwave fire."
    ])
]

for e_i, (e_title, e_col, e_bullets) in enumerate(effects_data):
    ey = hero_y1 + 120 + e_i * (eff_card_h + 35)
    draw.rounded_rectangle([(eff_x1, ey), (eff_x1 + eff_w, ey + eff_card_h)], radius=16, fill=(28, 18, 15), outline=e_col, width=3)
    draw.rectangle([(eff_x1, ey), (eff_x1 + eff_w, ey + 75)], fill=(38, 25, 20))
    draw.line([(eff_x1, ey + 75), (eff_x1 + eff_w, ey + 75)], fill=e_col, width=2)
    draw.text((eff_x1 + 30, ey + 18), e_title, fill=e_col, font=font_mono_bold)
    
    for b_i, bullet in enumerate(e_bullets):
        draw.text((eff_x1 + 35, ey + 100 + b_i * 48), bullet, fill=(240, 220, 210), font=font_mono)

# 3. Bottom Card: Modpack Deliverables & Installation Matrix
bot_x1 = 80
bot_y1 = 3360
bot_x2 = WIDTH - 80
bot_y2 = HEIGHT - 80

draw.rounded_rectangle([(bot_x1, bot_y1), (bot_x2, bot_y2)], radius=24, fill=(20, 15, 14), outline=(80, 45, 25), width=4)
draw.rectangle([(bot_x1, bot_y1), (bot_x2, bot_y1 + 90)], fill=(32, 22, 18))
draw.line([(bot_x1, bot_y1 + 90), (bot_x2, bot_y1 + 90)], fill=(80, 45, 25), width=3)
draw.text((bot_x1 + 40, bot_y1 + 25), "MODPACK DELIVERABLES & RUNTIME ARCHITECTURE MATRIX", fill=(255, 230, 200), font=font_card_title)

# Deliverable Columns
deliv_cols = [
    ("PACKAGE TYPE", 550),
    ("FILE DELIVERABLE", 950),
    ("COMPATIBILITY", 600),
    ("CONTAINED ASSETS & ROLES", 1600),
    ("INSTALLATION / LAUNCH METHOD", 1300)
]
curr_x = bot_x1 + 40
table_header_y = bot_y1 + 115
for h_text, h_w in deliv_cols:
    draw.text((curr_x, table_header_y), h_text, fill=(255, 180, 40), font=font_mono_bold)
    curr_x += h_w

draw.line([(bot_x1 + 30, bot_y1 + 165), (bot_x2 - 30, bot_y1 + 165)], fill=(80, 45, 25), width=2)

deliv_rows = [
    ("Fabric Mod JAR", "blazing_mace_mod-fabric-26.2-1.0.0.jar", "Fabric >=0.16 (MC 26.2)", "Compiled Java 25 class files, Mixin hooks, 3D Blockbench mace.json model, 16x16 texture, recipes", "Drop into .minecraft/mods/ directory"),
    ("Modrinth Modpack", "Blazing_Mace_Modpack.mrpack", "Prism / CurseForge / Modrinth", "19 performance & utility mods (Sodium, Iris, Lithium, KubeJS, FerriteCore) + Blazing Mace mod", "Drag & drop into Prism Launcher, Modrinth App, or ATLauncher"),
    ("Direct-To-Minecraft", "Blazing_Mace_Mod_Direct_To_Minecraft.zip", "Fabric Loader 26.2 Profile", "Ready-to-extract folders: mods/, kubejs/, datapacks/, resourcepacks/, config/, shaderpacks/", "Extract directly into %APPDATA%/.minecraft folder"),
    ("Universal Installer", "Blazing_Mace_Modpack.zip", "Windows 1-Click Installer", "Complete modpack archive with install_blazing_mace_mod.bat installer + fabric-installer.jar", "Run install_blazing_mace_mod.bat to automatically install"),
    ("KubeJS Engine", "kubejs/startup_scripts/ + server_scripts/", "KubeJS Fabric 26.2", "JavaScript event handlers for 3x3 shaped crafting, AoE smash shockwave, fireball right-click, tooltips", "Pre-installed in overrides/kubejs/ inside modpack"),
]

for row_i, r in enumerate(deliv_rows):
    ry = bot_y1 + 185 + row_i * 68
    bg_fill = (26, 18, 15) if row_i % 2 == 0 else (20, 15, 14)
    draw.rectangle([(bot_x1 + 30, ry - 6), (bot_x2 - 30, ry + 56)], fill=bg_fill)
    curr_x = bot_x1 + 40
    for col_i, val in enumerate(r):
        col_w = deliv_cols[col_i][1]
        text_color = (255, 230, 200) if col_i in (0, 1) else ((255, 180, 40) if col_i == 2 else (210, 190, 180))
        draw.text((curr_x, ry + 8), val, fill=text_color, font=font_mono)
        curr_x += col_w

# Save
canvas.save(out_8k_path, format='PNG', compress_level=3)
print(f"Master 8K Blazing Mace Showcase generated at {out_8k_path}")
