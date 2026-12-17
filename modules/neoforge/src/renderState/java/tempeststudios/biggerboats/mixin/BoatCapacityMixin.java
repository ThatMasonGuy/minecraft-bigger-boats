package tempeststudios.biggerboats.mixin;

import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityDimensions;
import net.minecraft.world.entity.animal.Animal;
import net.minecraft.world.phys.Vec3;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import tempeststudios.biggerboats.BiggerBoats;
import tempeststudios.biggerboats.BiggerBoatsGeometry;
import tempeststudios.biggerboats.BoatTargets;

// The named class moved in 1.21.11. Only one target exists in each installed game.
@Pseudo
@Mixin(targets = {BoatTargets.ORIGINAL, BoatTargets.MOVED}, remap = false)
public abstract class BoatCapacityMixin {
    @Inject(method = "getMaxPassengers", at = @At("HEAD"), cancellable = true)
    private void biggerboats$getMaxPassengers(CallbackInfoReturnable<Integer> cir) {
        if (!((Entity) (Object) this).level().isClientSide()) {
            cir.setReturnValue(BiggerBoats.maxPassengers());
        }
    }

    @Inject(method = "getPassengerAttachmentPoint", at = @At("RETURN"), cancellable = true)
    private void biggerboats$spaceRiders(Entity passenger, EntityDimensions dimensions, float scale,
                                          CallbackInfoReturnable<Vec3> cir) {
        Entity boat = (Entity) (Object) this;
        var riders = boat.getPassengers();
        if (riders.size() <= BiggerBoatsGeometry.VANILLA_PASSENGERS) {
            return;
        }
        float seat = BiggerBoatsGeometry.seatOffset(riders.indexOf(passenger), riders.size());
        if (passenger instanceof Animal) {
            seat += 0.2F;
        }
        // Preserve the vanilla ride height without linking either AbstractBoat class.
        cir.setReturnValue(new Vec3(0.0D, cir.getReturnValue().y(), seat)
                .yRot(-boat.getYRot() * ((float) Math.PI / 180.0F)));
    }
}
