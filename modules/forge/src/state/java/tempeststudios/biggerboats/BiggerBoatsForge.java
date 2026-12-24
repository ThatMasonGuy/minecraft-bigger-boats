package tempeststudios.biggerboats;

import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.loading.FMLPaths;

@Mod("biggerboats")
public final class BiggerBoatsForge {
    public static void starting() {
        BiggerBoats.serverStarting(FMLPaths.CONFIGDIR.get());
    }
}
