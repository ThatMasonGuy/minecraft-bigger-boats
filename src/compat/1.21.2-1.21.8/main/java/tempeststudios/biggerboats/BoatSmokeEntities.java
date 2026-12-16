package tempeststudios.biggerboats;

import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntitySpawnReason;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.Level;

final class BoatSmokeEntities {
    private BoatSmokeEntities() {
    }

    static Entity boat(Level level) {
        return EntityType.OAK_BOAT.create(level, EntitySpawnReason.COMMAND);
    }

    static Player rider(Level level, int index) {
        // Use the game's player factory across the 1.21.6 constructor change.
        return new GameTestHelper(null) {
            @Override
            public ServerLevel getLevel() {
                return (ServerLevel) level;
            }
        }.makeMockPlayer(GameType.SURVIVAL);
    }
}
