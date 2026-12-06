import os
import json
import zipfile
import shutil

brain_dir = r'C:\Users\pedin\.gemini\antigravity\brain\870b5e3c-170f-4157-a633-b699e55c2cd5'
workspace = r'C:\Users\pedin\Downloads\Image gen'
bin_dir = os.path.join(brain_dir, 'blazing_mace_bin_v2')
src_dir = os.path.join(brain_dir, 'blazing_mace_src_v2')
extracted_mace = os.path.join(brain_dir, 'extracted')
mace_json_path = os.path.join(extracted_mace, 'assets', 'minecraft', 'models', 'item', 'mace.json')
mace_png_path = os.path.join(extracted_mace, 'assets', 'minecraft', 'textures', 'item', 'mace.png')
pack_png_path = os.path.join(extracted_mace, 'pack.png')

with open(mace_json_path, 'r', encoding='utf-8') as f:
    mace_json_content = f.read()

fabric_mod_json = {
    "schemaVersion": 1,
    "id": "blazing_mace_mod",
    "version": "1.0.0",
    "name": "Infernal Blazing Mace",
    "description": "Craftable legendary Blazing Mace (Mace in center + 8 Blaze Rods surrounding). Features fiery explosion smash shockwaves, fireball blast, and permanent fire resistance.",
    "authors": ["MuscleMad"],
    "license": "MIT",
    "icon": "assets/blazing_mace_mod/icon.png",
    "environment": "*",
    "entrypoints": {
        "main": ["com.modpack.blazingmace.fabric.BlazingMaceEntrypoint"],
        "client": ["com.modpack.blazingmace.fabric.BlazingMaceClientEntrypoint"]
    },
    "depends": {
        "fabricloader": ">=0.16.0",
        "fabric-api": "*",
        "minecraft": ">=26.2"
    }
}

crafting_recipe_json = {
    "type": "minecraft:crafting_shaped",
    "category": "equipment",
    "pattern": [
        "BBB",
        "BMB",
        "BBB"
    ],
    "key": {
        "B": { "item": "minecraft:blaze_rod" },
        "M": { "item": "minecraft:mace" }
    },
    "result": {
        "id": "minecraft:mace",
        "count": 1,
        "components": {
            "minecraft:custom_name": "{\"text\":\"Infernal Blazing Mace\",\"color\":\"gold\",\"bold\":true}",
            "minecraft:lore": [
                "{\"text\":\"Forged with 8 Blaze Rods encasing a heavy Mace core.\",\"color\":\"gray\",\"italic\":true}",
                "{\"text\":\"\",\"color\":\"gray\"}",
                "{\"text\":\"✦ Fiery Smash: Erupts in an explosive 6-block fire crater\",\"color\":\"gold\"}",
                "{\"text\":\"✦ Inferno Strike: Burns targets for 12s on hit (+6 Fire Dmg)\",\"color\":\"red\"}",
                "{\"text\":\"✦ Right-Click: Hurls blazing fireball blast at enemies\",\"color\":\"yellow\"}",
                "{\"text\":\"✦ Passive: Permanent Fire Resistance while held\",\"color\":\"light_purple\"}"
            ],
            "minecraft:enchantments": {
                "levels": {
                    "minecraft:fire_aspect": 3,
                    "minecraft:unbreaking": 3
                }
            }
        }
    }
}

lang_json = {
    "item.blazing_mace_mod.blazing_mace": "Infernal Blazing Mace",
    "item.modpack.blazing_mace": "Infernal Blazing Mace",
    "tooltip.blazing_mace_mod.recipe": "Crafted with 8 Blaze Rods surrounding a Mace in a 3x3 Crafting Table."
}

# 1. Package Jar
jar_out_ws = os.path.join(workspace, 'blazing_mace_mod-fabric-26.2-1.0.0.jar')
jar_out_mc = os.path.expandvars(r'%APPDATA%\.minecraft\mods\blazing_mace_mod-fabric-26.2-1.0.0.jar')

def create_jar(target_path):
    with zipfile.ZipFile(target_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(bin_dir):
            for fl in files:
                full = os.path.join(root, fl)
                arc = os.path.relpath(full, bin_dir)
                z.write(full, arc)

        for root, _, files in os.walk(src_dir):
            for fl in files:
                full = os.path.join(root, fl)
                arc = 'src/' + os.path.relpath(full, src_dir).replace('\\', '/')
                z.write(full, arc)

        z.writestr('fabric.mod.json', json.dumps(fabric_mod_json, indent=2))
        z.writestr('pack.mcmeta', json.dumps({"pack": {"pack_format": 34, "description": "Blazing Mace Mod Assets"}}, indent=2))
        z.writestr('META-INF/MANIFEST.MF', "Manifest-Version: 1.0\nImplementation-Title: Blazing Mace Mod\nImplementation-Version: 1.0.0\nBuilt-By: MuscleMad\n\n")

        z.writestr('assets/minecraft/models/item/mace.json', mace_json_content)
        z.write(mace_png_path, 'assets/minecraft/textures/item/mace.png')
        z.writestr('assets/blazing_mace_mod/models/item/blazing_mace.json', mace_json_content)
        z.write(mace_png_path, 'assets/blazing_mace_mod/textures/item/blazing_mace.png')
        z.writestr('assets/blazing_mace_mod/lang/en_us.json', json.dumps(lang_json, indent=2))
        z.write(pack_png_path, 'assets/blazing_mace_mod/icon.png')

        z.writestr('data/modpack/recipes/blazing_mace_crafting.json', json.dumps(crafting_recipe_json, indent=2))
        z.writestr('data/minecraft/recipes/blazing_mace.json', json.dumps(crafting_recipe_json, indent=2))
        z.writestr('data/minecraft/tags/item/enchantable/mace.json', json.dumps({"values": ["minecraft:mace"]}, indent=2))

create_jar(jar_out_ws)
create_jar(jar_out_mc)
print(f"Packed clean zero-mixin jar to {jar_out_ws} and {jar_out_mc}")

# 2. Update Modpack Staging and Archives
staging = os.path.join(brain_dir, 'modpack_build_staging')
shutil.copyfile(jar_out_ws, os.path.join(staging, 'mods', 'blazing_mace_mod-fabric-26.2-1.0.0.jar'))

# Re-package archives
mrpack_out = os.path.join(workspace, 'Blazing_Mace_Modpack.mrpack')
direct_zip_out = os.path.join(workspace, 'Blazing_Mace_Mod_Direct_To_Minecraft.zip')
modpack_zip_out = os.path.join(workspace, 'Blazing_Mace_Modpack.zip')

# Re-run build_blazing_mace_modpack.py
import subprocess
res = subprocess.run(['python', os.path.join(brain_dir, 'build_blazing_mace_modpack.py')], capture_output=True, text=True)
print("Rebuild status:", res.returncode)

# Re-copy jar_out_ws to jar_out_mc just in case
shutil.copyfile(jar_out_ws, jar_out_mc)
print("ALL MODPACKS & ACTIVE .MINECRAFT/MODS UPDATED WITH CLEAN ZERO-MIXIN JAR!")
