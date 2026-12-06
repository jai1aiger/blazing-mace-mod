package com.modpack.blazingmace.fabric;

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
