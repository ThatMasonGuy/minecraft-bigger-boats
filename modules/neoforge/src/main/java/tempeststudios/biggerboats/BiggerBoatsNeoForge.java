package tempeststudios.biggerboats;

import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLPaths;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.server.ServerStartingEvent;

@Mod("biggerboats")
public final class BiggerBoatsNeoForge {
    public BiggerBoatsNeoForge() {
        NeoForge.EVENT_BUS.addListener(ServerStartingEvent.class,
                event -> BiggerBoats.serverStarting(FMLPaths.CONFIGDIR.get()));
    }
}
