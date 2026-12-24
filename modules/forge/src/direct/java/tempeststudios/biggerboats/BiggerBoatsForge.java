package tempeststudios.biggerboats;

import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.server.ServerStartingEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.loading.FMLPaths;

@Mod("biggerboats")
public final class BiggerBoatsForge {
    public BiggerBoatsForge() {
        MinecraftForge.EVENT_BUS.addListener(BiggerBoatsForge::starting);
    }

    private static void starting(ServerStartingEvent event) {
        BiggerBoats.serverStarting(FMLPaths.CONFIGDIR.get());
    }
}
