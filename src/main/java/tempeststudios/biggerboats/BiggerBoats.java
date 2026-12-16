package tempeststudios.biggerboats;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.loader.api.FabricLoader;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class BiggerBoats implements ModInitializer {
    public static final String MOD_ID = "bigger-boats";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);
    private static int maxPassengers = BiggerBoatsConfig.DEFAULT_PASSENGERS;

    public static int maxPassengers() {
        return maxPassengers;
    }

    @Override
    public void onInitialize() {
        ServerLifecycleEvents.SERVER_STARTING.register(server -> {
            var file = FabricLoader.getInstance().getConfigDir().resolve(MOD_ID + ".properties");
            maxPassengers = BiggerBoatsConfig.loadMaxPassengers(file);
            LOGGER.info("Bigger Boats server started with maxPassengers={}.", maxPassengers);
        });
        BiggerBoatsServerSmokeTest.registerIfEnabled();
    }
}
