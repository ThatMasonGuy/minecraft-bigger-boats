package tempeststudios.biggerboats.mixin;

import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.animal.Animal;
import net.minecraft.world.entity.vehicle.Boat;
import net.minecraft.world.phys.Vec3;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import tempeststudios.biggerboats.BiggerBoats;
import tempeststudios.biggerboats.BiggerBoatsGeometry;

@Mixin(Boat.class)
public abstract class BoatCapacityMixin {
    @Inject(method = "getMaxPassengers", at = @At("HEAD"), cancellable = true)
    private void biggerboats$getMaxPassengers(CallbackInfoReturnable<Integer> cir) {
        if (!((Entity) (Object) this).level().isClientSide()) {
            cir.setReturnValue(BiggerBoats.maxPassengers());
        }
    }

    // Vanilla changed rider height APIs in 1.20.2. Keep its Y coordinate and rotation logic.
    @ModifyVariable(method = "positionRider", at = @At("HEAD"), argsOnly = true, ordinal = 0)
    private Entity.MoveFunction biggerboats$spaceRiders(Entity.MoveFunction move) {
        Boat boat = (Boat) (Object) this;
        int count = boat.getPassengers().size();
        if (count <= BiggerBoatsGeometry.VANILLA_PASSENGERS) {
            return move;
        }

        return (passenger, x, y, z) -> {
            int index = boat.getPassengers().indexOf(passenger);
            float seat = BiggerBoatsGeometry.seatOffset(index, count);
            if (passenger instanceof Animal) {
                seat += 0.2F;
            }
            Vec3 offset = new Vec3(0.0D, 0.0D, seat).yRot(-boat.getYRot() * ((float) Math.PI / 180.0F));
            move.accept(passenger, boat.getX() + offset.x, y, boat.getZ() + offset.z);
        };
    }
}
