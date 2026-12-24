package tempeststudios.biggerboats.installed.mixin;

import net.minecraft.server.MinecraftServer;
import net.minecraftforge.fml.config.ConfigTracker;
import net.minecraftforge.versions.forge.ForgeVersion;
import net.minecraftforge.server.ServerLifecycleHooks;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import tempeststudios.biggerboats.installed.InstalledTest;

@Mixin(value = ServerLifecycleHooks.class, remap = false)
public abstract class ServerProbe {
    // Forge 59.0.5 leaves a NightConfig executor running after the server stops.
    @Inject(method = "handleServerStopped", at = @At("TAIL"))
    private static void biggerboats$stopped(CallbackInfo ci) {
        if (Boolean.getBoolean("biggerboats.installedTest") && "59.0.5".equals(ForgeVersion.getVersion())) {
            ConfigTracker.INSTANCE.forceUnload();
        }
    }

    @Inject(method = "handleServerStarted", at = @At("TAIL"))
    private static void biggerboats$started(MinecraftServer server, CallbackInfo ci) {
        if (Boolean.getBoolean("biggerboats.installedTest")) {
            InstalledTest.started(server);
        }
    }
}
