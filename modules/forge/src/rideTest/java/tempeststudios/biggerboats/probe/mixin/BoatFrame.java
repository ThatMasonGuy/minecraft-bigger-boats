package tempeststudios.biggerboats.probe.mixin;

import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.entity.BoatRenderer;
import net.minecraft.world.entity.vehicle.Boat;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(BoatRenderer.class)
public abstract class BoatFrame {
    @Unique private boolean biggerboats$seen;

    // Compare the actual submitted model transform and live entity positions.
    @Inject(method = "render(Lnet/minecraft/world/entity/vehicle/Boat;FFLcom/mojang/blaze3d/vertex/PoseStack;Lnet/minecraft/client/renderer/MultiBufferSource;I)V",
            at = @At(value = "INVOKE", target = "Lcom/mojang/blaze3d/vertex/PoseStack;popPose()V", ordinal = 0))
    private void biggerboats$frame(Boat boat, float yaw, float delta, PoseStack poses,
                                   MultiBufferSource buffer, int light, CallbackInfo ci) {
        var riders = boat.getPassengers();
        if (biggerboats$seen || riders.size() != 6 || !Boolean.getBoolean("biggerboats.enhanced")) {
            return;
        }
        float det = Math.abs(poses.last().pose().determinant3x3());
        if (!Float.isFinite(det) || Math.abs(det - 2.0F) > 0.01F) {
            return;
        }
        for (int i = 1; i < riders.size(); i++) {
            double gap = riders.get(i).position().subtract(riders.get(i - 1).position()).horizontalDistance();
            if (!Double.isFinite(gap) || Math.abs(gap - 0.6) > 0.02) {
                return;
            }
        }
        biggerboats$seen = true;
        System.out.println("BIGGERBOATS_FORGE_FRAME_PASS riders=6 spacing=0.6 scale=2");
    }
}
