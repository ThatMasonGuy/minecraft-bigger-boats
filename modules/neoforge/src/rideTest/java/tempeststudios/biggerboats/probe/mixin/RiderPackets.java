package tempeststudios.biggerboats.probe.mixin;

import net.minecraft.server.network.ServerGamePacketListenerImpl;
import net.minecraft.network.protocol.game.ServerboundMovePlayerPacket;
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
        if (!RideTest.ROTATION_PACKETS) {
            RideTest.record(((ServerGamePacketListenerImpl) (Object) this).player, false);
        }
    }

    // Since 1.21.2 input is sent only on changes. A riding client still sends Rot every tick.
    @Inject(method = "handleMovePlayer", at = @At("RETURN"))
    private void biggerboats$rotation(ServerboundMovePlayerPacket packet, CallbackInfo ci) {
        if (RideTest.ROTATION_PACKETS && packet instanceof ServerboundMovePlayerPacket.Rot) {
            RideTest.record(((ServerGamePacketListenerImpl) (Object) this).player, false);
        }
    }

    @Inject(method = "handleMoveVehicle", at = @At("TAIL"))
    private void biggerboats$vehicle(CallbackInfo ci) {
        RideTest.record(((ServerGamePacketListenerImpl) (Object) this).player, true);
    }
}
