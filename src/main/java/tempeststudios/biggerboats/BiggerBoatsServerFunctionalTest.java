package tempeststudios.biggerboats;

import net.minecraft.server.MinecraftServer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.Level;

import java.util.ArrayList;
import java.util.List;

/** Exercises the installed capacity and seat mixins using vanilla entities on a running server. */
final class BiggerBoatsServerFunctionalTest {
    private BiggerBoatsServerFunctionalTest() {
    }

    static void verify(MinecraftServer server) {
        int limit = BiggerBoats.maxPassengers();
        Level world = server.overworld();
        Entity boat = BoatSmokeEntities.boat(world);
        require(boat != null, "Could not create oak boat");
        List<Entity> riders = new ArrayList<>();
        try {
            boat.setPos(0.5D, 256.0D, 0.5D);
            boat.setYRot(0.0F);
            for (int i = 0; i <= limit; i++) {
                Entity rider = BoatSmokeEntities.rider(world, i);
                riders.add(rider);
                rider.setPos(0.5D, 256.0D, 0.5D);
            }
            for (int i = 0; i < limit; i++) {
                // startRiding(Entity) uses the normal, non-forced capacity check.
                require(riders.get(i).startRiding(boat), "Rider " + (i + 1) + " could not board");
                require(boat.getPassengers().size() == i + 1, "Passenger count did not increase");
                require(riders.get(i).getVehicle() == boat, "Rider vehicle link was not updated");
                require(boat.getControllingPassenger() == riders.get(0), "First player lost control");
                verifySeats(boat);
            }
            require(boat.getPassengers().equals(riders.subList(0, limit)), "Passenger order changed");
            Entity extra = riders.get(limit);
            require(!extra.startRiding(boat), "Overflow rider was accepted");
            require(boat.getPassengers().size() == limit, "Capacity changed after overflow attempt");

            Entity departing = riders.get(0);
            departing.stopRiding();
            require(boat.getPassengers().size() == limit - 1, "Dismount did not release a seat");
            require(departing.getVehicle() == null, "Dismounted vehicle link remains");
            require(boat.getControllingPassenger() == (limit == 1 ? null : riders.get(1)),
                    "Control did not pass to the next player");
            verifySeats(boat);
            require(extra.startRiding(boat), "Released seat could not be reused");
            require(boat.getPassengers().size() == limit && boat.getPassengers().get(limit - 1) == extra,
                    "Replacement passenger was not placed in the free seat");
            verifySeats(boat);

            extra.stopRiding();
            // These players aren't added to the world. Tick down vanilla's dismount cooldown.
            for (int i = 0; i < 60; i++) {
                departing.baseTick();
            }
            require(departing.startRiding(boat), "Original player could not remount");
            require(boat.getControllingPassenger() == (limit == 1 ? departing : riders.get(1)),
                    "Remount changed the driver unexpectedly");
            verifySeats(boat);
            System.out.println("BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS riders=" + limit
                    + " overflowRejected=true seatsSeparated=true driverVerified=true remount=true");
        } finally {
            // Entities are deliberately never registered in the world's persistent entity store.
            for (Entity rider : riders) {
                if (rider.getVehicle() != null) {
                    rider.stopRiding();
                }
                rider.discard();
            }
            boat.discard();
        }
    }

    private static void verifySeats(Entity boat) {
        double previousZ = Double.POSITIVE_INFINITY;
        for (Entity rider : boat.getPassengers()) {
            boat.positionRider(rider);
            require(Double.isFinite(rider.getZ()), "Seat position was not finite");
            require(previousZ - rider.getZ() > 0.49D, "Passenger seats overlap or are out of order");
            previousZ = rider.getZ();
        }
    }

    private static void require(boolean condition, String failure) {
        if (!condition) {
            throw new IllegalStateException("Bigger Boats functional test failed: " + failure);
        }
    }
}
