package tempeststudios.biggerboats;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static tempeststudios.biggerboats.BiggerBoatsGeometry.boatLengthScale;
import static tempeststudios.biggerboats.BiggerBoatsGeometry.seatOffset;

class BiggerBoatsGeometryTest {
    @Test
    void preservesExistingLayouts() {
        assertEquals(1.0F, boatLengthScale(0));
        assertEquals(1.0F, boatLengthScale(1));
        assertEquals(1.0F, boatLengthScale(2));
        assertEquals(1.25F, boatLengthScale(3));
        assertEquals(1.5F, boatLengthScale(4));
        assertEquals(0.55F, seatOffset(0, 3));
        assertEquals(-0.85F, seatOffset(2, 3));
        assertEquals(0.75F, seatOffset(0, 4));
        assertEquals(-0.95F, seatOffset(3, 4));
    }

    @Test
    void usesLiveCountForEverySeatRegardlessOfConfiguredLimit() {
        for (int count = 3; count <= BiggerBoatsConfig.MAX_SUPPORTED_PASSENGERS; count++) {
            assertTrue(boatLengthScale(count) > boatLengthScale(count - 1));
            for (int seat = 1; seat < count; seat++) {
                assertTrue(seatOffset(seat - 1, count) - seatOffset(seat, count) >= 0.49F);
            }
        }
        assertEquals(2.0F, boatLengthScale(6));
        assertEquals(1.4F, seatOffset(0, 6), 0.0001F);
        assertEquals(-1.6F, seatOffset(5, 6), 0.0001F);
    }
}
