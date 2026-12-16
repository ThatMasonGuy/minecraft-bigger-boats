package tempeststudios.biggerboats;

import com.mojang.authlib.GameProfile;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntitySpawnReason;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.Level;

import java.util.UUID;

final class BoatSmokeEntities {
    private BoatSmokeEntities() {
    }

    static Entity boat(Level level) {
        return EntityType.OAK_BOAT.create(level, EntitySpawnReason.COMMAND);
    }

    static Player rider(Level level, int index) {
        var profile = new GameProfile(UUID.randomUUID(), "BoatRider" + index);
        return new Player(level, profile) {
            @Override
            public GameType gameMode() {
                return GameType.SURVIVAL;
            }
        };
    }
}
