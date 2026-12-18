package tempeststudios.biggerboats.probe;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.protocol.game.ServerboundInteractPacket;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntitySpawnReason;
import net.minecraft.world.phys.Vec3;

final class RideBoat {
    static final boolean ROTATION_PACKETS = true;

    static Entity create(ServerLevel level, int y) {
        for (var type : BuiltInRegistries.ENTITY_TYPE) {
            if ("entity.minecraft.oak_boat".equals(type.getDescriptionId())) {
                var boat = type.create(level, EntitySpawnReason.COMMAND);
                boat.setPos(0.5, y, 0.5);
                return boat;
            }
        }
        throw new IllegalStateException("Oak boat not registered");
    }

    static ServerboundInteractPacket interaction(Entity boat) {
        if (!ServerboundInteractPacket.class.isRecord()) {
            return ServerboundInteractPacket.createInteractionPacket(boat, false, InteractionHand.MAIN_HAND);
        }
        // The 26.4 packet is a record. Its constructor is absent from the compile anchor.
        try {
            return ServerboundInteractPacket.class
                    .getConstructor(int.class, InteractionHand.class, Vec3.class, boolean.class)
                    .newInstance(boat.getId(), InteractionHand.MAIN_HAND, Vec3.ZERO, false);
        } catch (ReflectiveOperationException failure) {
            throw new IllegalStateException("Unknown interaction packet", failure);
        }
    }
}
