package tempeststudios.biggerboats.probe;

import net.minecraft.network.protocol.game.ServerboundInteractPacket;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.vehicle.Boat;

final class RideBoat {
    static final boolean ROTATION_PACKETS = false;

    static Entity create(ServerLevel level, int y) {
        return new Boat(level, 0.5, y, 0.5);
    }

    static ServerboundInteractPacket interaction(Entity boat) {
        return ServerboundInteractPacket.createInteractionPacket(boat, false, InteractionHand.MAIN_HAND);
    }
}
