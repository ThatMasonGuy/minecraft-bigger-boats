package tempeststudios.biggerboats.probe;

import net.minecraft.server.level.ServerPlayer;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.tick.ServerTickEvent;

@Mod(value = "biggerboats_probe", dist = Dist.DEDICATED_SERVER)
public final class NeoRideObserver extends RideTest {
    public NeoRideObserver() {
        if (Boolean.getBoolean("biggerboats.rideTest")) {
            NeoForge.EVENT_BUS.addListener(ServerTickEvent.Post.class, e -> run(e.getServer()));
        }
    }

    @Override
    protected boolean expectedPeer(ServerPlayer player) {
        return player.connection.getConnectionType().isOther();
    }
}
