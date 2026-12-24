package tempeststudios.biggerboats.installed;

import java.util.Arrays;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.renderer.entity.BoatRenderer;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.ScreenEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import tempeststudios.biggerboats.BiggerBoatsGeometry;

@Mod.EventBusSubscriber(modid = "biggerboats_test", value = Dist.CLIENT)
public final class ClientProbe {
    private static int frames;

    @SubscribeEvent
    public static void rendered(ScreenEvent.Render.Post event) {
        if (!Boolean.getBoolean("biggerboats.installedTest")
                || !(event.getScreen() instanceof TitleScreen) || ++frames != 60) {
            return;
        }
        if (Arrays.stream(BoatRenderer.class.getDeclaredMethods())
                .noneMatch(method -> method.getName().contains("biggerboats$stretchBoat"))) {
            throw new IllegalStateException("Missing BoatRenderer injection");
        }
        for (int count = 3; count <= 8; count++) {
            if (BiggerBoatsGeometry.boatLengthScale(count) <= BiggerBoatsGeometry.boatLengthScale(count - 1)
                    || BiggerBoatsGeometry.seatOffset(count - 1, count) >= BiggerBoatsGeometry.seatOffset(count - 2, count)) {
                throw new IllegalStateException("Invalid geometry at " + count);
            }
        }
        System.out.println("BIGGERBOATS_FORGE_CLIENT_PASS renderer=BoatRenderer geometryThrough=8");
        Minecraft.getInstance().stop();
    }
}
