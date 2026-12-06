package com.modpack.blazingmace;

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
