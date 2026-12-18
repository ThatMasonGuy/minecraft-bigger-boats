package tempeststudios.biggerboats;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.loader.api.FabricLoader;

public final class BiggerBoatsFabric implements ModInitializer {
    @Override
    public void onInitialize() {
        ServerLifecycleEvents.SERVER_STARTING.register(server ->
                BiggerBoats.serverStarting(FabricLoader.getInstance().getConfigDir()));
        BiggerBoatsServerSmokeTest.registerIfEnabled();
    }
}
