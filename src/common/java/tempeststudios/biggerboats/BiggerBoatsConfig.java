package tempeststudios.biggerboats;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.Properties;

final class BiggerBoatsConfig {
    static final int DEFAULT_PASSENGERS = 4;
    static final int MAX_SUPPORTED_PASSENGERS = 8;
    private static final String KEY = "maxPassengers";

    private BiggerBoatsConfig() {
    }

    static int loadMaxPassengers(Path file) {
        try {
            if (Files.notExists(file)) {
                Files.writeString(file, """
                        # Maximum riders per regular boat, including the driver and mobs (1-%d).
                        # Restart the server or reopen the single-player world after editing.
                        %s=%d
                        """.formatted(MAX_SUPPORTED_PASSENGERS, KEY, DEFAULT_PASSENGERS),
                        StandardOpenOption.CREATE_NEW);
                return DEFAULT_PASSENGERS;
            }

            Properties properties = new Properties();
            try (var reader = Files.newBufferedReader(file)) {
                properties.load(reader);
            }
            int limit = Integer.parseInt(properties.getProperty(KEY, "").trim());
            if (limit >= 1 && limit <= MAX_SUPPORTED_PASSENGERS) {
                return limit;
            }
        } catch (IOException | SecurityException e) {
            BiggerBoats.LOGGER.warn("Cannot read or create {}. Using {} passengers. {}",
                    file, DEFAULT_PASSENGERS, e.getMessage());
            return DEFAULT_PASSENGERS;
        } catch (IllegalArgumentException e) {
            // Malformed property escapes and missing or non-integer limits use the same fallback.
        }
        BiggerBoats.LOGGER.warn("Invalid {} in {}. Expected an integer from 1 to {}. Using {} passengers.",
                KEY, file, MAX_SUPPORTED_PASSENGERS, DEFAULT_PASSENGERS);
        return DEFAULT_PASSENGERS;
    }
}
