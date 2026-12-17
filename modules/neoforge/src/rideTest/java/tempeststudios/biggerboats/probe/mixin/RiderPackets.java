package tempeststudios.biggerboats.probe.mixin;

import net.minecraft.server.network.ServerGamePacketListenerImpl;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import tempeststudios.biggerboats.probe.RideTest;

@Mixin(ServerGamePacketListenerImpl.class)
public abstract class RiderPackets {
    // TAIL runs after the packet handler has moved onto the game thread.
    @Inject(method = "handlePlayerInput", at = @At("TAIL"))
    private void biggerboats$input(CallbackInfo ci) {
        RideTest.record(((ServerGamePacketListenerImpl) (Object) this).player, false);
    }

    @Inject(method = "handleMoveVehicle", at = @At("TAIL"))
    private void biggerboats$vehicle(CallbackInfo ci) {
        RideTest.record(((ServerGamePacketListenerImpl) (Object) this).player, true);
    }
}
