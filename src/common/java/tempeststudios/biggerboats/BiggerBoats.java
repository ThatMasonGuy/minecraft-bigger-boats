package tempeststudios.biggerboats;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.nio.file.Path;

public final class BiggerBoats {
    public static final String MOD_ID = "bigger-boats";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);
    private static int maxPassengers = BiggerBoatsConfig.DEFAULT_PASSENGERS;

    private BiggerBoats() {
    }

    public static int maxPassengers() {
        return maxPassengers;
    }

    public static void serverStarting(Path configDirectory) {
        maxPassengers = BiggerBoatsConfig.loadMaxPassengers(configDirectory.resolve(MOD_ID + ".properties"));
        LOGGER.info("Bigger Boats server started with maxPassengers={}.", maxPassengers);
    }
}
