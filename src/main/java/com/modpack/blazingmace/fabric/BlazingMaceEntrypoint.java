package com.modpack.blazingmace.fabric;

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
