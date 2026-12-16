package tempeststudios.biggerboats;

public final class BiggerBoatsGeometry {
    public static final int VANILLA_PASSENGERS = 2;
    private static final float[] THREE_SEATS = {0.55F, -0.15F, -0.85F};
    private static final float[] FOUR_SEATS = {0.75F, 0.25F, -0.35F, -0.95F};

    private BiggerBoatsGeometry() {
    }

    public static float seatOffset(int passengerIndex, int passengerCount) {
        // Both sides know the live passenger list, even when only the server knows the limit.
        if (passengerCount <= 1) {
            return 0.0F;
        }
        int index = Math.max(0, Math.min(passengerIndex, passengerCount - 1));
        return switch (passengerCount) {
            case 2 -> index == 0 ? 0.2F : -0.6F;
            case 3 -> THREE_SEATS[index];
            case 4 -> FOUR_SEATS[index];
            // Keep the four-seat midpoint and allow a player's width for each rider.
            default -> ((passengerCount - 1) * 0.5F - index) * 0.6F - 0.1F;
        };
    }

    public static float boatLengthScale(int passengerCount) {
        return passengerCount <= VANILLA_PASSENGERS
                ? 1.0F
                : 1.0F + (passengerCount - VANILLA_PASSENGERS) * 0.25F;
    }
}
