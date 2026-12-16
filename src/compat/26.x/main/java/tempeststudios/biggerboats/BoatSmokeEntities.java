package tempeststudios.biggerboats;

import com.mojang.authlib.GameProfile;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntitySpawnReason;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.Level;

import java.util.UUID;

final class BoatSmokeEntities {
    private BoatSmokeEntities() {
    }

    static Entity boat(Level level) {
        // The oak boat constant moved between 26.x releases. Its registry ID is stable.
        return BuiltInRegistries.ENTITY_TYPE.getValue(Identifier.withDefaultNamespace("oak_boat"))
                .create(level, EntitySpawnReason.COMMAND);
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
