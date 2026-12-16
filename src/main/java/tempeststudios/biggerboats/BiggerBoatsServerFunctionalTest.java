package tempeststudios.biggerboats;

import net.minecraft.server.MinecraftServer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;

import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.List;

/** Exercises the installed capacity and seat mixins using vanilla entities on a running server. */
final class BiggerBoatsServerFunctionalTest {
    private BiggerBoatsServerFunctionalTest() {
    }

    static void verify(MinecraftServer server) {
        int limit = BiggerBoats.maxPassengers();
        Level world = server.overworld();
        Entity boat = createEntity(world, "OAK_BOAT");
        List<Entity> riders = new ArrayList<>();
        try {
            boat.setPos(0.5D, 256.0D, 0.5D);
            boat.setYRot(0.0F);
            for (int i = 0; i <= limit; i++) {
                Entity rider = createEntity(world, "CHICKEN");
                riders.add(rider);
                rider.setPos(0.5D, 256.0D, 0.5D);
            }
            for (int i = 0; i < limit; i++) {
                // startRiding(Entity) uses the normal, non-forced capacity check.
                require(riders.get(i).startRiding(boat), "Rider " + (i + 1) + " could not board");
                require(boat.getPassengers().size() == i + 1, "Passenger count did not increase");
                require(riders.get(i).getVehicle() == boat, "Rider vehicle link was not updated");
            }
            require(boat.getPassengers().equals(riders.subList(0, limit)), "Passenger order changed");
            Entity extra = riders.get(limit);
            require(!extra.startRiding(boat), "Overflow rider was accepted");
            require(boat.getPassengers().size() == limit, "Capacity changed after overflow attempt");

            // Invoke the REAL boat position logic, not BiggerBoatsGeometry directly.
            double previousZ = Double.POSITIVE_INFINITY;
            for (Entity rider : boat.getPassengers()) {
                boat.positionRider(rider);
                require(Double.isFinite(rider.getZ()), "Seat position was not finite");
                require(previousZ - rider.getZ() > 0.25D, "Passenger seats overlap or are out of order");
                previousZ = rider.getZ();
            }

            Entity departing = riders.get(limit - 1);
            departing.stopRiding();
            require(boat.getPassengers().size() == limit - 1, "Dismount did not release a seat");
            require(departing.getVehicle() == null, "Dismounted vehicle link remains");
            require(extra.startRiding(boat), "Released seat could not be reused");
            require(boat.getPassengers().size() == limit && boat.getPassengers().get(limit - 1) == extra,
                    "Replacement passenger was not placed in the free seat");
            System.out.println("BIGGERBOATS_SERVER_FUNCTIONAL_TEST_PASS riders=" + limit
                    + " overflowRejected=true seatsSeparated=true remount=true");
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

    private static Entity createEntity(Level world, String field) {
        try {
            // Stable 26.3+ moved the EntityType constants to EntityTypes and use EntitySpawnReason.
            // Reflect only this construction boundary to keep the historical remapped profiles buildable.
            Class<?> types = Class.forName("net.minecraft.world.entity.EntityTypes");
            Class<?> reason = Class.forName("net.minecraft.world.entity.EntitySpawnReason");
            EntityType<?> type = (EntityType<?>) types.getField(field).get(null);
            Method create = EntityType.class.getMethod("create", Level.class, reason);
            Entity entity = (Entity) create.invoke(type, world, reason.getField("COMMAND").get(null));
            require(entity != null, "Could not construct vanilla entity " + field);
            return entity;
        } catch (ReflectiveOperationException ex) {
            throw new IllegalStateException("Bigger Boats functional test could not create " + field, ex);
        }
    }

    private static void require(boolean condition, String failure) {
        if (!condition) {
            throw new IllegalStateException("Bigger Boats functional test failed: " + failure);
        }
    }
}
