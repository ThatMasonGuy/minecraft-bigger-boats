package tempeststudios.biggerboats.mixin;

import net.minecraftforge.server.ServerLifecycleHooks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import tempeststudios.biggerboats.BiggerBoatsForge;

// Forge fires ServerStartingEvent on different event buses either side of 1.21.6.
// This hook runs on every dedicated and integrated start on both APIs.
@Mixin(value = ServerLifecycleHooks.class, remap = false)
public abstract class ServerConfigMixin {
    @Inject(method = "handleServerStarting", at = @At("HEAD"))
    private static void biggerboats$loadConfig(CallbackInfoReturnable<Boolean> ci) {
        BiggerBoatsForge.starting();
    }
}
