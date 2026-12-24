package tempeststudios.biggerboats.installed;

import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.server.ServerStartedEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.versions.forge.ForgeVersion;
import net.minecraftforge.versions.mcp.MCPVersion;
import tempeststudios.biggerboats.BiggerBoats;

@Mod("biggerboats_test")
public final class InstalledTest {
    public InstalledTest() {
        if (Boolean.getBoolean("biggerboats.installedTest")) {
            System.out.println("BIGGERBOATS_FORGE_RUNTIME game=" + MCPVersion.getMCVersion()
                    + " forge=" + ForgeVersion.getVersion());
            MinecraftForge.EVENT_BUS.addListener(InstalledTest::started);
        }
    }

    private static void started(ServerStartedEvent event) {
        var server = event.getServer();
        if (!server.isDedicatedServer() || !"127.0.0.1".equals(server.getLocalIp())
                || BiggerBoats.maxPassengers() != 6) {
            throw new IllegalStateException("Expected the isolated six-rider test server");
        }
        BiggerBoatsServerFunctionalTest.verify(server);
        System.out.println("BIGGERBOATS_FORGE_SERVER_PASS");
        server.halt(false);
    }
}
