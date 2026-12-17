package tempeststudios.biggerboats.installed;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntitySpawnReason;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.Level;

final class BoatSmokeEntities {
    private BoatSmokeEntities() {
    }

    static Entity boat(Level level) {
        // OAK_BOAT moved to EntityTypes and the identifier class was renamed.
        for (var type : BuiltInRegistries.ENTITY_TYPE) {
            if ("entity.minecraft.oak_boat".equals(type.getDescriptionId())) {
                return type.create(level, EntitySpawnReason.COMMAND);
            }
        }
        throw new IllegalStateException("Oak boat not registered");
    }

    static Player rider(Level level, int index) {
        return new GameTestHelper(null) {
            @Override
            public ServerLevel getLevel() {
                return (ServerLevel) level;
            }
        }.makeMockPlayer(GameType.SURVIVAL);
    }
}
