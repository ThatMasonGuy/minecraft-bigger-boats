package tempeststudios.biggerboats;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

class BiggerBoatsConfigTest {
    @TempDir
    Path directory;

    @Test
    void serverStartsReloadTheSharedConfigPath() throws IOException {
        Path config = directory.resolve("bigger-boats.properties");
        Files.writeString(config, "maxPassengers=6\n");
        BiggerBoats.serverStarting(directory);
        assertEquals(6, BiggerBoats.maxPassengers());
        Files.delete(config);
        BiggerBoats.serverStarting(directory);
        assertEquals(4, BiggerBoats.maxPassengers());
        assertTrue(Files.readString(config).contains("maxPassengers=4"));
    }

    @Test
    void createsDefaultAndReadsEditsOnSubsequentStarts() throws IOException {
        Path file = directory.resolve("bigger-boats.properties");
        assertEquals(4, BiggerBoatsConfig.loadMaxPassengers(file));
        assertTrue(Files.readString(file).contains("maxPassengers=4"));
        for (int limit = 1; limit <= 8; limit++) {
            Files.writeString(file, "# custom settings\nmaxPassengers = " + limit + " \n");
            assertEquals(limit, BiggerBoatsConfig.loadMaxPassengers(file));
        }
    }

    @ParameterizedTest
    @ValueSource(strings = {"", "other=6", "maxPassengers=", "maxPassengers=0", "maxPassengers=-1",
            "maxPassengers=9", "maxPassengers=3.5", "maxPassengers=2147483648",
            "maxPassengers=lots", "maxPassengers=\\uXYZW"})
    void invalidInputFallsBackWithoutOverwriting(String input) throws IOException {
        Path file = Files.writeString(directory.resolve("bigger-boats.properties"), input);
        assertEquals(4, BiggerBoatsConfig.loadMaxPassengers(file));
        assertEquals(input, Files.readString(file));
    }

    @Test
    void inaccessibleConfigFallsBack() {
        assertEquals(4, BiggerBoatsConfig.loadMaxPassengers(directory));
    }
}
