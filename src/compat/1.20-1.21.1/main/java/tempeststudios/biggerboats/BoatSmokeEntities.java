package tempeststudios.biggerboats;

import com.mojang.authlib.GameProfile;
import net.minecraft.core.BlockPos;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

import java.util.UUID;

final class BoatSmokeEntities {
    private BoatSmokeEntities() {
    }

    static Entity boat(Level level) {
        return EntityType.BOAT.create(level);
    }

    static Player rider(Level level, int index) {
        var profile = new GameProfile(UUID.randomUUID(), "BoatRider" + index);
        return new Player(level, BlockPos.ZERO, 0.0F, profile) {
            @Override
            public boolean isSpectator() {
                return false;
            }

            @Override
            public boolean isCreative() {
                return false;
            }
        };
    }
}
