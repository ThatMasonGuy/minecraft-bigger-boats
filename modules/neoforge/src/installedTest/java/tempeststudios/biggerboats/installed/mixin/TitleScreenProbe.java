package tempeststudios.biggerboats.installed.mixin;

import java.util.Arrays;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import tempeststudios.biggerboats.BiggerBoatsGeometry;

@Mixin(TitleScreen.class)
public abstract class TitleScreenProbe {
    @Unique private int biggerboats$ticks;

    @Inject(method = "tick", at = @At("TAIL"))
    private void biggerboats$check(CallbackInfo ci) throws ClassNotFoundException {
        if (!Boolean.getBoolean("biggerboats.installedTest") || ++biggerboats$ticks != 60) {
            return;
        }
        String renderer = System.getProperty("biggerboats.renderer");
        var type = Class.forName("net.minecraft.client.renderer.entity." + renderer);
        if (Arrays.stream(type.getDeclaredMethods())
                .noneMatch(method -> method.getName().contains("biggerboats$stretchBoat"))) {
            throw new IllegalStateException("Missing renderer injection on " + renderer);
        }
        for (int count = 3; count <= 8; count++) {
            if (BiggerBoatsGeometry.boatLengthScale(count) <= BiggerBoatsGeometry.boatLengthScale(count - 1)
                    || BiggerBoatsGeometry.seatOffset(count - 1, count) >= BiggerBoatsGeometry.seatOffset(count - 2, count)) {
                throw new IllegalStateException("Invalid geometry at " + count);
            }
        }
        System.out.println("BIGGERBOATS_NEOFORGE_CLIENT_PASS renderer=" + renderer + " geometryThrough=8");
        Minecraft.getInstance().stop();
    }
}
