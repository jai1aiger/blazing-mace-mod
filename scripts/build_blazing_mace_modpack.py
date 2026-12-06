import os
import sys
import json
import zipfile
import shutil

brain_dir = r'C:\Users\pedin\.gemini\antigravity\brain\870b5e3c-170f-4157-a633-b699e55c2cd5'
workspace = r'C:\Users\pedin\Downloads\Image gen'
staging = os.path.join(brain_dir, 'modpack_build_staging')
extracted_mace = os.path.join(brain_dir, 'extracted')
mace_json_path = os.path.join(extracted_mace, 'assets', 'minecraft', 'models', 'item', 'mace.json')
mace_png_path = os.path.join(extracted_mace, 'assets', 'minecraft', 'textures', 'item', 'mace.png')
pack_png_path = os.path.join(extracted_mace, 'pack.png')
mod_icon_path = os.path.join(workspace, 'blazing_mace_square_icon.png')

with open(mace_json_path, 'r', encoding='utf-8') as f:
    mace_model_dict = json.load(f)

fire_mace_model_dict = json.loads(json.dumps(mace_model_dict))
fire_mace_model_dict["textures"] = {
    "1": "minecraft:item/fire_mace",
    "particle": "minecraft:item/fire_mace"
}

item_def_fire_mace = {
    "model": {
        "type": "minecraft:model",
        "model": "minecraft:item/fire_mace"
    }
}
item_def_mace = {
    "model": {
        "type": "minecraft:model",
        "model": "minecraft:item/mace"
    }
}

shaped_recipe_json = {
    "type": "minecraft:crafting_shaped",
    "category": "equipment",
    "key": {
        "B": "minecraft:blaze_rod",
        "M": "minecraft:mace"
    },
    "pattern": [
        "BBB",
        "BMB",
        "BBB"
    ],
    "result": {
        "id": "minecraft:mace",
        "count": 1,
        "components": {
            "minecraft:item_model": "minecraft:fire_mace",
            "minecraft:custom_name": "Infernal Fire Mace",
            "minecraft:lore": [
                "Forged with 8 Blaze Rods encasing a heavy Mace core.",
                "",
                "✦ Fiery Smash: Erupts in an explosive 6-block fire crater",
                "✦ Inferno Strike: Burns targets for 12s on hit (+6 Fire Dmg)",
                "✦ Right-Click: Hurls blazing fireball blast at enemies",
                "✦ Passive: Permanent Fire Resistance while held"
            ],
            "minecraft:enchantments": {
                "minecraft:fire_aspect": 3,
                "minecraft:unbreaking": 3
            },
            "minecraft:custom_data": {
                "fire_mace": True,
                "blazing_mace": True
            }
        }
    }
}

shapeless_recipe_json = {
    "type": "minecraft:crafting_shapeless",
    "category": "equipment",
    "ingredients": [
        "minecraft:mace",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod",
        "minecraft:blaze_rod"
    ],
    "result": {
        "id": "minecraft:mace",
        "count": 1,
        "components": {
            "minecraft:item_model": "minecraft:fire_mace",
            "minecraft:custom_name": "Infernal Fire Mace",
            "minecraft:lore": [
                "Forged with 8 Blaze Rods encasing a heavy Mace core.",
                "",
                "✦ Fiery Smash: Erupts in an explosive 6-block fire crater",
                "✦ Inferno Strike: Burns targets for 12s on hit (+6 Fire Dmg)",
                "✦ Right-Click: Hurls blazing fireball blast at enemies",
                "✦ Passive: Permanent Fire Resistance while held"
            ],
            "minecraft:enchantments": {
                "minecraft:fire_aspect": 3,
                "minecraft:unbreaking": 3
            },
            "minecraft:custom_data": {
                "fire_mace": True,
                "blazing_mace": True
            }
        }
    }
}

advancement_recipe_unlock = {
    "parent": "minecraft:recipes/root",
    "criteria": {
        "has_blaze_rod": {
            "conditions": {
                "items": [{"items": "minecraft:blaze_rod"}]
            },
            "trigger": "minecraft:inventory_changed"
        },
        "has_mace": {
            "conditions": {
                "items": [{"items": "minecraft:mace"}]
            },
            "trigger": "minecraft:inventory_changed"
        },
        "has_the_recipe": {
            "conditions": {
                "recipe": "minecraft:fire_mace"
            },
            "trigger": "minecraft:recipe_unlocked"
        }
    },
    "requirements": [
        ["has_the_recipe", "has_blaze_rod", "has_mace"]
    ],
    "rewards": {
        "recipes": [
            "minecraft:fire_mace",
            "minecraft:fire_mace_shapeless"
        ]
    }
}

# 1. Update Datapack in staging
datapack_dir = os.path.join(staging, 'datapacks', 'blazing_mace_pack')
shutil.rmtree(datapack_dir, ignore_errors=True)
os.makedirs(os.path.join(datapack_dir, 'data', 'modpack', 'recipe'), exist_ok=True)
os.makedirs(os.path.join(datapack_dir, 'data', 'minecraft', 'recipe'), exist_ok=True)
os.makedirs(os.path.join(datapack_dir, 'data', 'minecraft', 'advancement', 'recipes', 'combat'), exist_ok=True)
os.makedirs(os.path.join(datapack_dir, 'data', 'minecraft', 'tags', 'item', 'enchantable'), exist_ok=True)

with open(os.path.join(datapack_dir, 'pack.mcmeta'), 'w', encoding='utf-8') as f:
    json.dump({"pack": {"pack_format": 107, "supported_formats": [1, 999], "description": "Infernal Fire Mace 3x3 Crafting & Datapack"}}, f, indent=2)

with open(os.path.join(datapack_dir, 'data', 'modpack', 'recipe', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(shaped_recipe_json, f, indent=2)

with open(os.path.join(datapack_dir, 'data', 'minecraft', 'recipe', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(shaped_recipe_json, f, indent=2)

with open(os.path.join(datapack_dir, 'data', 'minecraft', 'recipe', 'fire_mace_shapeless.json'), 'w', encoding='utf-8') as f:
    json.dump(shapeless_recipe_json, f, indent=2)

with open(os.path.join(datapack_dir, 'data', 'minecraft', 'advancement', 'recipes', 'combat', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(advancement_recipe_unlock, f, indent=2)

with open(os.path.join(datapack_dir, 'data', 'minecraft', 'tags', 'item', 'enchantable', 'mace.json'), 'w', encoding='utf-8') as f:
    json.dump({"values": ["minecraft:mace"]}, f, indent=2)

# 2. Update Resourcepack in staging
rp_dir = os.path.join(staging, 'resourcepacks', 'blazing_mace_3d_pack')
shutil.rmtree(rp_dir, ignore_errors=True)
for sub in [
    os.path.join(rp_dir, 'assets', 'minecraft', 'items'),
    os.path.join(rp_dir, 'assets', 'minecraft', 'models', 'item'),
    os.path.join(rp_dir, 'assets', 'minecraft', 'textures', 'item'),
    os.path.join(rp_dir, 'assets', 'modpack', 'items'),
    os.path.join(rp_dir, 'assets', 'modpack', 'models', 'item'),
    os.path.join(rp_dir, 'assets', 'modpack', 'textures', 'item')
]:
    os.makedirs(sub, exist_ok=True)

with open(os.path.join(rp_dir, 'pack.mcmeta'), 'w', encoding='utf-8') as f:
    json.dump({"pack": {"pack_format": 88, "supported_formats": [1, 999], "description": "3D Blazing Mace Blockbench Model"}}, f, indent=2)

shutil.copyfile(pack_png_path, os.path.join(rp_dir, 'pack.png'))
with open(os.path.join(rp_dir, 'assets', 'minecraft', 'items', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(item_def_fire_mace, f, indent=2)
with open(os.path.join(rp_dir, 'assets', 'minecraft', 'items', 'mace.json'), 'w', encoding='utf-8') as f:
    json.dump(item_def_mace, f, indent=2)
with open(os.path.join(rp_dir, 'assets', 'minecraft', 'models', 'item', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(fire_mace_model_dict, f, indent=2)
with open(os.path.join(rp_dir, 'assets', 'minecraft', 'models', 'item', 'mace.json'), 'w', encoding='utf-8') as f:
    json.dump(mace_model_dict, f, indent=2)
shutil.copyfile(mace_png_path, os.path.join(rp_dir, 'assets', 'minecraft', 'textures', 'item', 'fire_mace.png'))
shutil.copyfile(mace_png_path, os.path.join(rp_dir, 'assets', 'minecraft', 'textures', 'item', 'mace.png'))

with open(os.path.join(rp_dir, 'assets', 'modpack', 'items', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(item_def_fire_mace, f, indent=2)
with open(os.path.join(rp_dir, 'assets', 'modpack', 'items', 'blazing_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(item_def_fire_mace, f, indent=2)
with open(os.path.join(rp_dir, 'assets', 'modpack', 'models', 'item', 'fire_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(fire_mace_model_dict, f, indent=2)
with open(os.path.join(rp_dir, 'assets', 'modpack', 'models', 'item', 'blazing_mace.json'), 'w', encoding='utf-8') as f:
    json.dump(fire_mace_model_dict, f, indent=2)
shutil.copyfile(mace_png_path, os.path.join(rp_dir, 'assets', 'modpack', 'textures', 'item', 'fire_mace.png'))
shutil.copyfile(mace_png_path, os.path.join(rp_dir, 'assets', 'modpack', 'textures', 'item', 'blazing_mace.png'))

# 3. Modrinth Index JSON
modrinth_index = {
    "formatVersion": 1,
    "game": "minecraft",
    "versionId": "1.0.0",
    "name": "Blazing Mace Modpack",
    "summary": "Craftable Infernal Fire Mace (3x3 Crafting Table: Mace in center surrounded by 8 Blaze Rods), Fiery Smash Shockwave, Fireball Blast, and Full 3D Voxel Model for Fabric 26.2.",
    "files": [],
    "dependencies": {
        "minecraft": "26.2",
        "fabric-loader": "0.19.5"
    }
}

# 4. Build Blazing_Mace_Modpack.mrpack
mrpack_out = os.path.join(workspace, 'Blazing_Mace_Modpack.mrpack')
with zipfile.ZipFile(mrpack_out, 'w', compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr('modrinth.index.json', json.dumps(modrinth_index, indent=2))
    if os.path.exists(mod_icon_path):
        z.write(mod_icon_path, 'icon.png')

    for folder in ['mods', 'config', 'shaderpacks', 'kubejs', 'datapacks', 'resourcepacks']:
        f_path = os.path.join(staging, folder)
        if os.path.exists(f_path):
            for root, _, files in os.walk(f_path):
                for fl in files:
                    full = os.path.join(root, fl)
                    arc = 'overrides/' + folder + '/' + os.path.relpath(full, f_path).replace('\\', '/')
                    z.write(full, arc)

print(f"Built {mrpack_out} ({os.path.getsize(mrpack_out):,} bytes)")

# 5. Build Direct-To-Minecraft zip
direct_zip_out = os.path.join(workspace, 'Blazing_Mace_Mod_Direct_To_Minecraft.zip')
with zipfile.ZipFile(direct_zip_out, 'w', compression=zipfile.ZIP_DEFLATED) as z:
    for folder in ['mods', 'config', 'shaderpacks', 'kubejs', 'datapacks', 'resourcepacks']:
        f_path = os.path.join(staging, folder)
        if os.path.exists(f_path):
            for root, _, files in os.walk(f_path):
                for fl in files:
                    full = os.path.join(root, fl)
                    arc = folder + '/' + os.path.relpath(full, f_path).replace('\\', '/')
                    z.write(full, arc)
    install_bat = os.path.join(staging, 'install_blazing_mace_mod.bat')
    if os.path.exists(install_bat):
        z.write(install_bat, 'install_blazing_mace_mod.bat')

print(f"Built {direct_zip_out} ({os.path.getsize(direct_zip_out):,} bytes)")

# 6. Build General Modpack zip
modpack_zip_out = os.path.join(workspace, 'Blazing_Mace_Modpack.zip')
with zipfile.ZipFile(modpack_zip_out, 'w', compression=zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(staging):
        for fl in files:
            full = os.path.join(root, fl)
            arc = os.path.relpath(full, staging).replace('\\', '/')
            z.write(full, arc)

print(f"Built {modpack_zip_out} ({os.path.getsize(modpack_zip_out):,} bytes)")
print("ALL MODPACK REBUILDS COMPLETED!")
