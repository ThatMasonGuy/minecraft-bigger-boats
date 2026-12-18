package tempeststudios.biggerboats.mixin;

import com.llamalad7.mixinextras.sugar.Local;
import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.renderer.entity.AbstractBoatRenderer;
import net.minecraft.client.renderer.entity.state.BoatRenderState;
import net.minecraft.client.renderer.entity.state.EntityRenderState;
import net.minecraft.world.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import tempeststudios.biggerboats.BiggerBoatsGeometry;

import java.util.Map;
import java.util.WeakHashMap;

@Mixin(AbstractBoatRenderer.class)
public abstract class BiggerBoatsRendererMixin {
    @Unique
    private static final Map<BoatRenderState, Integer> BIGGERBOATS_PASSENGER_COUNTS = new WeakHashMap<>();

    @Inject(method = "extractRenderState(Lnet/minecraft/world/entity/Entity;Lnet/minecraft/client/renderer/entity/state/EntityRenderState;F)V",
            at = @At("TAIL"))
    private void biggerboats$capturePassengerCount(Entity entity, EntityRenderState state, float delta, CallbackInfo ci) {
        if (state instanceof BoatRenderState boatState) {
            BIGGERBOATS_PASSENGER_COUNTS.put(boatState, entity.getPassengers().size());
        }
    }

    // Only the first two arguments are shared. Avoid linking a collector or camera class from another release.
    @Inject(method = {
            "render(Lnet/minecraft/client/renderer/entity/state/BoatRenderState;Lcom/mojang/blaze3d/vertex/PoseStack;Lnet/minecraft/client/renderer/MultiBufferSource;I)V",
            "submit(Lnet/minecraft/client/renderer/entity/state/BoatRenderState;Lcom/mojang/blaze3d/vertex/PoseStack;Lnet/minecraft/client/renderer/SubmitNodeCollector;Lnet/minecraft/client/renderer/state/CameraRenderState;)V",
            "submit(Lnet/minecraft/client/renderer/entity/state/BoatRenderState;Lcom/mojang/blaze3d/vertex/PoseStack;Lnet/minecraft/client/renderer/SubmitNodeCollector;Lnet/minecraft/client/renderer/state/level/CameraRenderState;)V"
    }, at = @At(value = "INVOKE", target = "Lcom/mojang/blaze3d/vertex/PoseStack;scale(FFF)V",
            ordinal = 0, shift = At.Shift.AFTER), require = 1, allow = 1)
    private void biggerboats$stretchBoat(CallbackInfo ci, @Local(argsOnly = true) BoatRenderState state,
                                         @Local(argsOnly = true) PoseStack poseStack) {
        float scale = BiggerBoatsGeometry.boatLengthScale(BIGGERBOATS_PASSENGER_COUNTS.getOrDefault(state, 0));
        if (scale != 1.0F) {
            poseStack.scale(1.0F, 1.0F, scale);
        }
    }
}
