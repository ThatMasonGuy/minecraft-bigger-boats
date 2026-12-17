package tempeststudios.biggerboats.installed;

import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.server.ServerStartedEvent;
import tempeststudios.biggerboats.BiggerBoats;

@Mod("biggerboats_test")
public final class InstalledTest {
    public InstalledTest() {
        if (Boolean.getBoolean("biggerboats.installedTest")) {
            NeoForge.EVENT_BUS.addListener(ServerStartedEvent.class, event -> {
                var server = event.getServer();
                if (!server.isDedicatedServer() || !"127.0.0.1".equals(server.getLocalIp())
                        || BiggerBoats.maxPassengers() != 6) {
                    throw new IllegalStateException("Expected the isolated six-rider test server");
                }
                BiggerBoatsServerFunctionalTest.verify(server);
                System.out.println("BIGGERBOATS_NEOFORGE_SERVER_PASS");
                server.halt(false);
            });
        }
    }
}
