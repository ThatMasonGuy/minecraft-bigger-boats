package tempeststudios.biggerboats.clientprobe;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.ModList;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.client.event.ClientTickEvent;
import net.neoforged.neoforge.common.NeoForge;
import tempeststudios.biggerboats.BiggerBoatsGeometry;

@Mod(value = "biggerboats_client_probe", dist = Dist.CLIENT)
public final class ClientSmoke {
    private int ticks;

    public ClientSmoke() {
        NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class, event -> tick(Minecraft.getInstance()));
    }

    private void tick(Minecraft client) {
        if (!(client.screen instanceof TitleScreen) || client.getOverlay() != null || ++ticks != 120) {
            return;
        }
        try {
            var expected = Path.of(System.getProperty("biggerboats.smokeJar"));
            var loaded = ModList.get().getModFileById("biggerboats").getFile().getFilePath();
            var staged = Path.of("mods").resolve(expected.getFileName());
            if (!Files.isSameFile(loaded, staged) || Files.mismatch(expected, staged) != -1) {
                throw new IllegalStateException("Expected the staged Bigger Boats jar, got " + loaded);
            }
            // Mixin prefixes the handler name when it copies it into the target.
            var renderer = Class.forName("net.minecraft.client.renderer.entity." + System.getProperty("biggerboats.renderer"));
            if (Arrays.stream(renderer.getDeclaredMethods())
                    .noneMatch(method -> method.getName().contains("biggerboats$stretchBoat"))) {
                throw new IllegalStateException(renderer.getName() + " is missing the Bigger Boats handler");
            }
            for (int count = 3; count <= 8; count++) {
                if (BiggerBoatsGeometry.boatLengthScale(count) <= BiggerBoatsGeometry.boatLengthScale(count - 1)
                        || BiggerBoatsGeometry.seatOffset(count - 1, count) >= BiggerBoatsGeometry.seatOffset(count - 2, count)) {
                    throw new IllegalStateException("Invalid geometry at " + count + " riders");
                }
            }
            Files.writeString(Path.of("client-passed.txt"),
                    "BIGGERBOATS_NEOFORGE_CLIENT_PASS renderer=" + renderer.getSimpleName() + " geometryThrough=8 jar=" + loaded);
            client.stop();
        } catch (ClassNotFoundException e) {
            throw new IllegalStateException(e);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
