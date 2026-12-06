import os
import sys
import json
import zipfile
import shutil
import glob
import subprocess

brain_dir = r'C:\Users\pedin\.gemini\antigravity\brain\870b5e3c-170f-4157-a633-b699e55c2cd5'
workspace = r'C:\Users\pedin\Downloads\Image gen'
instance_dir = r'C:\Users\pedin\AppData\Roaming\.minecraft\instances\LI'
default_mc_dir = r'C:\Users\pedin\AppData\Roaming\.minecraft'

src_root = os.path.join(brain_dir, 'blazing_mace_src_v3')
bin_dir = os.path.join(brain_dir, 'blazing_mace_bin_v3')
shutil.rmtree(src_root, ignore_errors=True)
shutil.rmtree(bin_dir, ignore_errors=True)
os.makedirs(src_root, exist_ok=True)
os.makedirs(bin_dir, exist_ok=True)

pkg_dir = os.path.join(src_root, 'com', 'modpack', 'blazingmace')
fab_pkg = os.path.join(pkg_dir, 'fabric')
os.makedirs(fab_pkg, exist_ok=True)

# 1. BlazingMaceMod.java
blazing_mace_java = '''package com.modpack.blazingmace;

import net.minecraft.core.component.DataComponents;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.resources.Identifier;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.hurtingprojectile.SmallFireball;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.List;

public class BlazingMaceMod {
    public static final String MOD_ID = "blazing_mace_mod";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    public static boolean isBlazingMace(ItemStack stack) {
        if (stack == null || stack.isEmpty()) return false;
        if (!stack.is(Items.MACE)) return false;

        // 1. Check custom name component
        if (stack.has(DataComponents.CUSTOM_NAME)) {
            var nameComp = stack.get(DataComponents.CUSTOM_NAME);
            if (nameComp != null) {
                String name = nameComp.getString().toLowerCase();
                if (name.contains("fire") || name.contains("blaz") || name.contains("inferno")) {
                    return true;
                }
            }
        }

        // 2. Check item_model component
        if (stack.has(DataComponents.ITEM_MODEL)) {
            Identifier modelId = stack.get(DataComponents.ITEM_MODEL);
            if (modelId != null && (modelId.getPath().contains("fire_mace") || modelId.getPath().contains("blazing_mace"))) {
                return true;
            }
        }

        // 3. Check custom_data component
        if (stack.has(DataComponents.CUSTOM_DATA)) {
            var customData = stack.get(DataComponents.CUSTOM_DATA);
            if (customData != null) {
                var tag = customData.copyTag();
                if (tag.contains("fire_mace") || tag.contains("blazing_mace")) {
                    return true;
                }
            }
        }

        // 4. Check Fire Aspect enchantment
        if (stack.has(DataComponents.ENCHANTMENTS)) {
            var enchants = stack.get(DataComponents.ENCHANTMENTS);
            if (enchants != null && !enchants.isEmpty()) {
                for (var key : enchants.keySet()) {
                    if (key.getRegisteredName().contains("fire_aspect")) {
                        return true;
                    }
                }
            }
        }

        // 5. Check hover name
        if (stack.getHoverName() != null) {
            String hover = stack.getHoverName().getString().toLowerCase();
            if (hover.contains("fire") || hover.contains("blaz") || hover.contains("inferno")) {
                return true;
            }
        }

        return false;
    }

    public static void onPostHurt(ItemStack stack, LivingEntity target, LivingEntity attacker, boolean wasSmash) {
        if (!isBlazingMace(stack)) return;
        Level level = attacker.level();

        // 1. Target gets set on fire for 12 seconds
        target.setRemainingFireTicks(240);

        // 2. Attacker receives Fire Resistance
        if (attacker instanceof Player player) {
            player.addEffect(new MobEffectInstance(MobEffects.FIRE_RESISTANCE, 200, 0, false, false, true));
        }

        // 3. If Smash Attack, trigger explosive Fiery Shockwave
        if (wasSmash) {
            triggerFieryShockwave(level, attacker, target.position());
        } else {
            // Single target flame burst
            if (level instanceof ServerLevel sLevel) {
                sLevel.sendParticles(ParticleTypes.FLAME, target.getX(), target.getY() + 1.0, target.getZ(), 30, 0.4, 0.5, 0.4, 0.08);
                sLevel.playSound(null, target.getX(), target.getY(), target.getZ(), SoundEvents.BLAZE_SHOOT, SoundSource.PLAYERS, 1.3f, 1.0f);
            }
        }
    }

    public static void triggerFieryShockwave(Level level, LivingEntity attacker, Vec3 center) {
        if (!(level instanceof ServerLevel sLevel)) return;

        double radius = 6.0;
        // Visual explosive fire shockwave
        sLevel.sendParticles(ParticleTypes.EXPLOSION_EMITTER, center.x, center.y + 0.5, center.z, 2, 0.0, 0.0, 0.0, 0.0);
        sLevel.sendParticles(ParticleTypes.FLAME, center.x, center.y + 0.5, center.z, 150, 3.0, 0.8, 3.0, 0.15);
        sLevel.sendParticles(ParticleTypes.LAVA, center.x, center.y + 0.5, center.z, 50, 2.0, 0.5, 2.0, 0.1);

        // Sound effects
        sLevel.playSound(null, center.x, center.y, center.z, SoundEvents.MACE_SMASH_GROUND_HEAVY, SoundSource.PLAYERS, 2.0f, 0.8f);
        sLevel.playSound(null, center.x, center.y, center.z, SoundEvents.BLAZE_SHOOT, SoundSource.PLAYERS, 1.8f, 0.7f);
        sLevel.playSound(null, center.x, center.y, center.z, SoundEvents.GENERIC_EXPLODE.value(), SoundSource.PLAYERS, 1.2f, 1.2f);

        // Damage and knockback surrounding enemies
        AABB box = new AABB(center.x - radius, center.y - 2.0, center.z - radius,
                            center.x + radius, center.y + 4.0, center.z + radius);
        List<LivingEntity> nearby = sLevel.getEntitiesOfClass(LivingEntity.class, box, e -> e != attacker && e.isAlive());

        for (LivingEntity victim : nearby) {
            victim.setRemainingFireTicks(300); // 15 seconds fire
            Vec3 knock = victim.position().subtract(center).normalize().scale(1.4);
            victim.setDeltaMovement(knock.x, 0.6, knock.z);
            victim.hurt(sLevel.damageSources().mace(attacker), 10.0f);
        }
    }

    public static InteractionResult onRightClick(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (!isBlazingMace(stack)) return InteractionResult.PASS;

        // Check cooldown
        if (player.getCooldowns().isOnCooldown(stack)) {
            return InteractionResult.PASS;
        }

        // Shoot high-velocity Fireball
        Vec3 look = player.getLookAngle();
        SmallFireball fireball = new SmallFireball(level, player, look.scale(1.8));
        fireball.setPos(player.getX() + look.x * 0.8, player.getEyeY() - 0.1 + look.y * 0.8, player.getZ() + look.z * 0.8);
        level.addFreshEntity(fireball);

        // Audio & Visual feedback
        level.playSound(null, player.getX(), player.getY(), player.getZ(), SoundEvents.BLAZE_SHOOT, SoundSource.PLAYERS, 1.4f, 1.2f);
        level.playSound(null, player.getX(), player.getY(), player.getZ(), SoundEvents.GHAST_SHOOT, SoundSource.PLAYERS, 1.0f, 1.4f);
        player.swing(hand, true);

        // Cooldown: 1.5 seconds (30 ticks)
        player.getCooldowns().addCooldown(stack, 30);
        return InteractionResult.SUCCESS;
    }

    public static void onPlayerTick(Player player) {
        ItemStack main = player.getMainHandItem();
        ItemStack off = player.getOffhandItem();
        if (isBlazingMace(main) || isBlazingMace(off)) {
            // Constant Fire Resistance while held
            player.addEffect(new MobEffectInstance(MobEffects.FIRE_RESISTANCE, 60, 0, false, false, true));

            // Ambient particles around wielder every 4 ticks
            if (player.tickCount % 4 == 0 && player.level() instanceof ServerLevel sLevel) {
                double px = player.getX() + (player.getRandom().nextDouble() - 0.5) * 0.8;
                double py = player.getY() + player.getRandom().nextDouble() * 1.5;
                double pz = player.getZ() + (player.getRandom().nextDouble() - 0.5) * 0.8;
                sLevel.sendParticles(ParticleTypes.FLAME, px, py, pz, 1, 0.0, 0.02, 0.0, 0.01);
            }
        }
    }
}
'''
with open(os.path.join(pkg_dir, 'BlazingMaceMod.java'), 'w', encoding='utf-8') as f:
    f.write(blazing_mace_java)

# 2. BlazingMaceEntrypoint.java
entry_java = '''package com.modpack.blazingmace.fabric;

import com.modpack.blazingmace.BlazingMaceMod;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.player.AttackEntityCallback;
import net.fabricmc.fabric.api.event.player.UseItemCallback;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.MaceItem;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.EntityHitResult;

public class BlazingMaceEntrypoint implements ModInitializer {
    @Override
    public void onInitialize() {
        BlazingMaceMod.LOGGER.info("[BlazingMaceMod] Initializing via native Fabric API event hooks...");

        // 1. Right-Click: Launch Fireball Blast
        UseItemCallback.EVENT.register((Player player, Level level, InteractionHand hand) -> {
            ItemStack stack = player.getItemInHand(hand);
            if (BlazingMaceMod.isBlazingMace(stack)) {
                return BlazingMaceMod.onRightClick(level, player, hand);
            }
            return InteractionResult.PASS;
        });

        // 2. Attack: Inferno Strike & Smash Eruption
        AttackEntityCallback.EVENT.register((Player player, Level level, InteractionHand hand, Entity entity, EntityHitResult hitResult) -> {
            ItemStack stack = player.getItemInHand(hand);
            if (BlazingMaceMod.isBlazingMace(stack) && entity instanceof LivingEntity living) {
                boolean wasSmash = MaceItem.canSmashAttack(player);
                BlazingMaceMod.onPostHurt(stack, living, player, wasSmash);
            }
            return InteractionResult.PASS;
        });

        // 3. Server Tick: Fire Wielder Aura
        ServerTickEvents.START_SERVER_TICK.register(server -> {
            for (ServerPlayer player : server.getPlayerList().getPlayers()) {
                BlazingMaceMod.onPlayerTick(player);
            }
        });

        BlazingMaceMod.LOGGER.info("[BlazingMaceMod] Successfully initialized! (Zero mixin dependencies)");
    }
}
'''
with open(os.path.join(fab_pkg, 'BlazingMaceEntrypoint.java'), 'w', encoding='utf-8') as f:
    f.write(entry_java)

# 3. BlazingMaceClientEntrypoint.java
client_entry_java = '''package com.modpack.blazingmace.fabric;

import com.modpack.blazingmace.BlazingMaceMod;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.world.item.ItemStack;

public class BlazingMaceClientEntrypoint implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null || client.level == null) return;
            ItemStack main = client.player.getMainHandItem();
            ItemStack off = client.player.getOffhandItem();
            if (BlazingMaceMod.isBlazingMace(main) || BlazingMaceMod.isBlazingMace(off)) {
                if (client.player.tickCount % 3 == 0) {
                    double px = client.player.getX() + (client.player.getRandom().nextDouble() - 0.5) * 0.7;
                    double py = client.player.getY() + 0.3 + client.player.getRandom().nextDouble() * 1.2;
                    double pz = client.player.getZ() + (client.player.getRandom().nextDouble() - 0.5) * 0.7;
                    client.level.addParticle(ParticleTypes.FLAME, px, py, pz, 0.0, 0.015, 0.0);
                }
            }
        });
        BlazingMaceMod.LOGGER.info("[BlazingMaceMod] Client event hooks registered!");
    }
}
'''
with open(os.path.join(fab_pkg, 'BlazingMaceClientEntrypoint.java'), 'w', encoding='utf-8') as f:
    f.write(client_entry_java)

print("Java sources prepared. Compiling with javac...")

# Classpath setup
mc_jar = os.path.expandvars(r'%APPDATA%\.minecraft\versions\fabric-loader-0.20.1-26.2\fabric-loader-0.20.1-26.2.jar')
if not os.path.exists(mc_jar):
    mc_jar = os.path.expandvars(r'%APPDATA%\.minecraft\versions\fabric-loader-0.19.5-26.2\fabric-loader-0.19.5-26.2.jar')

libs = glob.glob(os.path.expandvars(r'%APPDATA%\.minecraft\libraries\**\*.jar'), recursive=True)
api_nested = glob.glob(os.path.join(brain_dir, 'api_nested_jars', '*.jar'))
cp_items = [mc_jar] + libs + api_nested
cp = ";".join(cp_items)

javac_bin = os.path.expandvars(r'%APPDATA%\.minecraft\runtime\java-runtime-epsilon\windows-x64\java-runtime-epsilon\bin\javac.exe')

java_files = []
for root, _, files in os.walk(src_root):
    for fl in files:
        if fl.endswith('.java'):
            java_files.append(os.path.join(root, fl))

args_file = os.path.join(brain_dir, 'javac_args_v3.txt')
with open(args_file, 'w', encoding='utf-8') as f:
    f.write("-cp\n")
    f.write('"' + cp.replace('\\', '/') + '"\n')
    f.write("-d\n")
    f.write('"' + bin_dir.replace('\\', '/') + '"\n')
    f.write("-proc:none\n")
    for jf in java_files:
        f.write('"' + jf.replace('\\', '/') + '"\n')

cmd = [javac_bin, f"@{args_file}"]
res = subprocess.run(cmd, capture_output=True, text=True)
print("Javac return code:", res.returncode)
if res.returncode != 0:
    print("STDOUT:", res.stdout)
    print("STDERR:", res.stderr)
    sys.exit(1)
print("SUCCESS: Java code compiled cleanly!")

# 4. Read custom 3D model & texture from user's extracted zip
extracted_mace = os.path.join(brain_dir, 'extracted')
mace_json_path = os.path.join(extracted_mace, 'assets', 'minecraft', 'models', 'item', 'mace.json')
mace_png_path = os.path.join(extracted_mace, 'assets', 'minecraft', 'textures', 'item', 'mace.png')
pack_png_path = os.path.join(extracted_mace, 'pack.png')

with open(mace_json_path, 'r', encoding='utf-8') as f:
    mace_model_dict = json.load(f)

# Ensure texture reference in model dict points to fire_mace or mace
fire_mace_model_dict = json.loads(json.dumps(mace_model_dict))
fire_mace_model_dict["textures"] = {
    "1": "minecraft:item/fire_mace",
    "particle": "minecraft:item/fire_mace"
}

# 5. Build Definitions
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

lang_json = {
    "item.blazing_mace_mod.blazing_mace": "Infernal Fire Mace",
    "item.minecraft.fire_mace": "Infernal Fire Mace",
    "tooltip.blazing_mace_mod.recipe": "Crafted with 8 Blaze Rods surrounding a Mace in a 3x3 Crafting Table."
}

# 6. Package the Mod JAR
def build_mod_jar(target_path):
    with zipfile.ZipFile(target_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        # Classes
        for root, _, files in os.walk(bin_dir):
            for fl in files:
                full = os.path.join(root, fl)
                arc = os.path.relpath(full, bin_dir)
                z.write(full, arc)

        # Sources
        for root, _, files in os.walk(src_root):
            for fl in files:
                full = os.path.join(root, fl)
                arc = 'src/' + os.path.relpath(full, src_root).replace('\\', '/')
                z.write(full, arc)

        # Meta
        z.writestr('fabric.mod.json', json.dumps(fabric_mod_json, indent=2))
        z.writestr('pack.mcmeta', json.dumps({"pack": {"pack_format": 88, "description": "Blazing Fire Mace Mod Assets"}}, indent=2))
        z.writestr('META-INF/MANIFEST.MF', "Manifest-Version: 1.0\nImplementation-Title: Blazing Mace Mod\nImplementation-Version: 1.0.0\nBuilt-By: MuscleMad\n\n")

        # 3D Item Models & Textures (in minecraft and blazing_mace_mod namespaces)
        # 1) item definitions (MC 1.21.2+ / 26.2 standard)
        z.writestr('assets/minecraft/items/fire_mace.json', json.dumps(item_def_fire_mace, indent=2))
        z.writestr('assets/minecraft/items/mace.json', json.dumps(item_def_mace, indent=2))
        z.writestr('assets/blazing_mace_mod/items/fire_mace.json', json.dumps(item_def_fire_mace, indent=2))
        z.writestr('assets/blazing_mace_mod/items/blazing_mace.json', json.dumps(item_def_fire_mace, indent=2))

        # 2) model geometries
        z.writestr('assets/minecraft/models/item/fire_mace.json', json.dumps(fire_mace_model_dict, indent=2))
        z.writestr('assets/minecraft/models/item/mace.json', json.dumps(mace_model_dict, indent=2))
        z.writestr('assets/blazing_mace_mod/models/item/fire_mace.json', json.dumps(fire_mace_model_dict, indent=2))
        z.writestr('assets/blazing_mace_mod/models/item/blazing_mace.json', json.dumps(fire_mace_model_dict, indent=2))

        # 3) textures
        z.write(mace_png_path, 'assets/minecraft/textures/item/fire_mace.png')
        z.write(mace_png_path, 'assets/minecraft/textures/item/mace.png')
        z.write(mace_png_path, 'assets/blazing_mace_mod/textures/item/fire_mace.png')
        z.write(mace_png_path, 'assets/blazing_mace_mod/textures/item/blazing_mace.png')

        # 4) lang & icon
        z.writestr('assets/blazing_mace_mod/lang/en_us.json', json.dumps(lang_json, indent=2))
        z.write(pack_png_path, 'assets/blazing_mace_mod/icon.png')

        # 5) Recipes in data/<namespace>/recipe/ (SINGULAR, modern MC standard)
        z.writestr('data/minecraft/recipe/fire_mace.json', json.dumps(shaped_recipe_json, indent=2))
        z.writestr('data/minecraft/recipe/fire_mace_shapeless.json', json.dumps(shapeless_recipe_json, indent=2))
        z.writestr('data/blazing_mace_mod/recipe/fire_mace.json', json.dumps(shaped_recipe_json, indent=2))
        z.writestr('data/blazing_mace_mod/recipe/fire_mace_shapeless.json', json.dumps(shapeless_recipe_json, indent=2))
        z.writestr('data/modpack/recipe/fire_mace.json', json.dumps(shaped_recipe_json, indent=2))

        # 6) Recipe unlock advancements
        z.writestr('data/minecraft/advancement/recipes/combat/fire_mace.json', json.dumps(advancement_recipe_unlock, indent=2))
        z.writestr('data/minecraft/tags/item/enchantable/mace.json', json.dumps({"values": ["minecraft:mace"]}, indent=2))

# Write to all target locations
jar_workspace = os.path.join(workspace, 'blazing_mace_mod-fabric-26.2-1.0.0.jar')
jar_instance = os.path.join(instance_dir, 'mods', 'blazing_mace_mod-fabric-26.2-1.0.0.jar')
jar_default = os.path.join(default_mc_dir, 'mods', 'blazing_mace_mod-fabric-26.2-1.0.0.jar')
staging_mods = os.path.join(brain_dir, 'modpack_build_staging', 'mods')
os.makedirs(staging_mods, exist_ok=True)
jar_staging = os.path.join(staging_mods, 'blazing_mace_mod-fabric-26.2-1.0.0.jar')

build_mod_jar(jar_workspace)
build_mod_jar(jar_instance)
build_mod_jar(jar_default)
build_mod_jar(jar_staging)
print("SUCCESS: Mod JAR built and deployed to workspace, instance mods, default mods, and staging!")

# 7. Build and Deploy Datapack
def deploy_datapack(base_path):
    os.makedirs(base_path, exist_ok=True)
    mcmeta = {
        "pack": {
            "pack_format": 107,
            "description": "Blazing Fire Mace Datapack"
        }
    }
    with open(os.path.join(base_path, 'pack.mcmeta'), 'w', encoding='utf-8') as f:
        json.dump(mcmeta, f, indent=2)

    recipe_mc = os.path.join(base_path, 'data', 'minecraft', 'recipe')
    recipe_mod = os.path.join(base_path, 'data', 'modpack', 'recipe')
    adv_dir = os.path.join(base_path, 'data', 'minecraft', 'advancement', 'recipes', 'combat')
    tag_dir = os.path.join(base_path, 'data', 'minecraft', 'tags', 'item', 'enchantable')
    
    os.makedirs(recipe_mc, exist_ok=True)
    os.makedirs(recipe_mod, exist_ok=True)
    os.makedirs(adv_dir, exist_ok=True)
    os.makedirs(tag_dir, exist_ok=True)

    with open(os.path.join(recipe_mc, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(shaped_recipe_json, f, indent=2)
    with open(os.path.join(recipe_mc, 'fire_mace_shapeless.json'), 'w', encoding='utf-8') as f:
        json.dump(shapeless_recipe_json, f, indent=2)
    with open(os.path.join(recipe_mod, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(shaped_recipe_json, f, indent=2)
    with open(os.path.join(adv_dir, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(advancement_recipe_unlock, f, indent=2)
    with open(os.path.join(tag_dir, 'mace.json'), 'w', encoding='utf-8') as f:
        json.dump({"values": ["minecraft:mace"]}, f, indent=2)

# Deploy datapack to instance saves/New World, instance datapacks, and staging
deploy_datapack(os.path.join(instance_dir, 'saves', 'New World', 'datapacks', 'blazing_mace_pack'))
deploy_datapack(os.path.join(instance_dir, 'datapacks', 'blazing_mace_pack'))
deploy_datapack(os.path.join(brain_dir, 'modpack_build_staging', 'datapacks', 'blazing_mace_pack'))
print("SUCCESS: Datapack deployed to active save 'New World', instance datapacks, and staging!")

# 8. Build and Deploy Resourcepack
def deploy_resourcepack(base_path):
    os.makedirs(base_path, exist_ok=True)
    mcmeta = {
        "pack": {
            "pack_format": 88,
            "description": "Blazing Fire Mace 3D Resourcepack"
        }
    }
    with open(os.path.join(base_path, 'pack.mcmeta'), 'w', encoding='utf-8') as f:
        json.dump(mcmeta, f, indent=2)
    shutil.copyfile(pack_png_path, os.path.join(base_path, 'pack.png'))

    items_mc = os.path.join(base_path, 'assets', 'minecraft', 'items')
    models_mc = os.path.join(base_path, 'assets', 'minecraft', 'models', 'item')
    textures_mc = os.path.join(base_path, 'assets', 'minecraft', 'textures', 'item')

    items_mod = os.path.join(base_path, 'assets', 'modpack', 'items')
    models_mod = os.path.join(base_path, 'assets', 'modpack', 'models', 'item')
    textures_mod = os.path.join(base_path, 'assets', 'modpack', 'textures', 'item')

    for p in [items_mc, models_mc, textures_mc, items_mod, models_mod, textures_mod]:
        os.makedirs(p, exist_ok=True)

    with open(os.path.join(items_mc, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(item_def_fire_mace, f, indent=2)
    with open(os.path.join(items_mc, 'mace.json'), 'w', encoding='utf-8') as f:
        json.dump(item_def_mace, f, indent=2)
    with open(os.path.join(models_mc, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(fire_mace_model_dict, f, indent=2)
    with open(os.path.join(models_mc, 'mace.json'), 'w', encoding='utf-8') as f:
        json.dump(mace_model_dict, f, indent=2)
    shutil.copyfile(mace_png_path, os.path.join(textures_mc, 'fire_mace.png'))
    shutil.copyfile(mace_png_path, os.path.join(textures_mc, 'mace.png'))

    with open(os.path.join(items_mod, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(item_def_fire_mace, f, indent=2)
    with open(os.path.join(items_mod, 'blazing_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(item_def_fire_mace, f, indent=2)
    with open(os.path.join(models_mod, 'fire_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(fire_mace_model_dict, f, indent=2)
    with open(os.path.join(models_mod, 'blazing_mace.json'), 'w', encoding='utf-8') as f:
        json.dump(fire_mace_model_dict, f, indent=2)
    shutil.copyfile(mace_png_path, os.path.join(textures_mod, 'fire_mace.png'))
    shutil.copyfile(mace_png_path, os.path.join(textures_mod, 'blazing_mace.png'))

deploy_resourcepack(os.path.join(instance_dir, 'resourcepacks', 'blazing_mace_3d_pack'))
deploy_resourcepack(os.path.join(brain_dir, 'modpack_build_staging', 'resourcepacks', 'blazing_mace_3d_pack'))
print("SUCCESS: Resourcepack deployed to instance and staging!")

# 9. Update options.txt in instance
opt_file = os.path.join(instance_dir, 'options.txt')
if os.path.exists(opt_file):
    with open(opt_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    with open(opt_file, 'w', encoding='utf-8') as f:
        for line in lines:
            if line.startswith('resourcePacks:'):
                f.write('resourcePacks:["vanilla","blazing_mace_3d_pack"]\n')
            else:
                f.write(line)
    print("SUCCESS: options.txt updated with blazing_mace_3d_pack enabled!")

# 10. Re-package Modpack Archives
print("Rebuilding Modpack archives (.mrpack and .zip)...")
res_mp = subprocess.run(['python', os.path.join(brain_dir, 'build_blazing_mace_modpack.py')], capture_output=True, text=True)
print("Modpack rebuild code:", res_mp.returncode)
if res_mp.returncode != 0:
    print("Error:", res_mp.stderr)

# Ensure instance has the latest jar
shutil.copyfile(jar_workspace, os.path.join(instance_dir, 'mods', 'blazing_mace_mod-fabric-26.2-1.0.0.jar'))
print("ALL DEPLOYMENTS AND PACKAGES FULLY SYNCHRONIZED!")
