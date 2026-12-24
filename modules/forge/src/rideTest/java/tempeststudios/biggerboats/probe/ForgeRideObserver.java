package tempeststudios.biggerboats.probe;

import net.minecraft.server.level.ServerPlayer;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.network.ConnectionType;
import net.minecraftforge.network.NetworkContext;

@Mod("biggerboats_probe")
public final class ForgeRideObserver extends RideTest {
    public ForgeRideObserver() {
        if (Boolean.getBoolean("biggerboats.rideTest")) {
            MinecraftForge.EVENT_BUS.addListener(this::tick);
        }
    }

    private void tick(TickEvent.ServerTickEvent.Post event) {
        run(event.getServer());
    }

    @Override
    protected boolean expectedPeer(ServerPlayer player) {
        var type = NetworkContext.get(player.connection.getConnection()).getType();
        boolean enhanced = Boolean.getBoolean("biggerboats.enhanced") && "BoatTest2".equals(player.getScoreboardName());
        return type == (enhanced ? ConnectionType.MODDED : ConnectionType.VANILLA);
    }
}
