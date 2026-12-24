package tempeststudios.biggerboats.installed;

import net.minecraft.server.MinecraftServer;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.versions.forge.ForgeVersion;
import net.minecraftforge.versions.mcp.MCPVersion;
import tempeststudios.biggerboats.BiggerBoats;

@Mod("biggerboats_test")
public final class InstalledTest {
    public InstalledTest() {
        System.out.println("BIGGERBOATS_FORGE_RUNTIME game=" + MCPVersion.getMCVersion()
                + " forge=" + ForgeVersion.getVersion());
    }

    public static void started(MinecraftServer server) {
        if (!server.isDedicatedServer() || !"127.0.0.1".equals(server.getLocalIp())
                || BiggerBoats.maxPassengers() != 6) {
            throw new IllegalStateException("Expected the isolated six-rider test server");
        }
        BiggerBoatsServerFunctionalTest.verify(server);
        System.out.println("BIGGERBOATS_FORGE_SERVER_PASS");
        server.halt(false);
    }
}
