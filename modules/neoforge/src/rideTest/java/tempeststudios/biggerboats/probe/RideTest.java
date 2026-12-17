package tempeststudios.biggerboats.probe;

import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.network.protocol.game.ServerboundInteractPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.vehicle.Boat;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.levelgen.Heightmap;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.tick.ServerTickEvent;

@Mod(value = "biggerboats_probe", dist = Dist.DEDICATED_SERVER)
public final class RideTest {
    private static final Map<ServerPlayer, Integer> inputs = new HashMap<>();
    private static final Map<ServerPlayer, Integer> vehicleMoves = new HashMap<>();
    private static Boat boat;

    private List<ServerPlayer> players;
    private int poolY;
    private int tick;
    private boolean done;

    public RideTest() {
        if (Boolean.getBoolean("biggerboats.rideTest")) {
            NeoForge.EVENT_BUS.addListener(ServerTickEvent.Post.class, e -> run(e.getServer()));
        }
    }

    public static void record(ServerPlayer player, boolean vehicle) {
        if (boat != null && player.getVehicle() == boat) {
            (vehicle ? vehicleMoves : inputs).merge(player, 1, Integer::sum);
        }
    }

    private void run(MinecraftServer server) {
        if (done || !server.isDedicatedServer() || !"127.0.0.1".equals(server.getLocalIp())) {
            return;
        }
        try {
            if (players == null) {
                var online = server.getPlayerList().getPlayers();
                if (online.size() < 7) {
                    return;
                }
                players = online.stream().sorted(Comparator.comparing(RideTest::name)).toList();
                require(players.size() == 7, "unexpected player count");
                for (int i = 0; i < players.size(); i++) {
                    var player = players.get(i);
                    require(name(player).equals("BoatTest" + (i + 1)) && player.connection.getConnectionType().isOther()
                            && !player.isSpectator() && !player.isCreative(), "unexpected player " + name(player));
                }
            }

            require(players.stream().allMatch(p -> p.connection.getConnection().isConnected()
                    && server.getPlayerList().getPlayer(p.getUUID()) == p), "player disconnected");
            tick++;
            if (tick == 60) {
                preparePool(server);
            } else if (tick >= 120 && tick <= 150 && tick % 5 == 0) {
                // Board one at a time, including a seventh attempt within reach.
                interact(players.get((tick - 120) / 5));
                inputs.clear();
                vehicleMoves.clear();
            } else if (tick == 250) {
                checkReplies(0);
                var driver = players.getFirst();
                driver.stopRiding();
                place(driver, 0);
                interact(players.getLast());
            } else if (tick == 350) {
                checkReplies(1);
                System.out.println("BIGGERBOATS_VANILLA_RIDE_TEST_PASS clients=7 seats=6 overflow=blocked driver=1->2");
                done = true;
                server.halt(false);
            }
            if (tick >= 150 && tick < 250) {
                checkSeats(0, players.getLast());
            } else if (tick >= 250 && tick < 350) {
                checkSeats(1, players.getFirst());
            }
        } catch (RuntimeException e) {
            System.out.println("BIGGERBOATS_VANILLA_RIDE_TEST_FAIL tick=" + tick + " " + e);
            done = true;
            server.halt(false);
        }
    }

    private void preparePool(MinecraftServer server) {
        var level = server.overworld();
        poolY = level.getHeight(Heightmap.Types.MOTION_BLOCKING, 0, 0);
        for (int x = -4; x <= 4; x++) {
            for (int z = -4; z <= 4; z++) {
                var pos = new BlockPos(x, poolY, z);
                level.setBlockAndUpdate(pos.below(), Blocks.STONE.defaultBlockState());
                var block = Math.abs(x) <= 1 && Math.abs(z) <= 1 ? Blocks.WATER : Blocks.STONE;
                level.setBlockAndUpdate(pos, block.defaultBlockState());
            }
        }
        for (int i = 0; i < players.size(); i++) {
            place(players.get(i), i);
        }
        boat = new Boat(level, 0.5, poolY + 1, 0.5);
        require(level.addFreshEntity(boat), "could not spawn boat");
    }

    private void place(ServerPlayer player, int i) {
        player.teleportTo(i < 4 ? -1.5 : 2.5, poolY + 1, (i % 4) - 1.0);
    }

    private void interact(ServerPlayer player) {
        require(!player.isPassenger() && player.canInteractWithEntity(boat, 0), "out of reach " + name(player));
        // Exercise normal reach and capacity checks. Forced mounting would bypass the limit.
        player.connection.handleInteract(ServerboundInteractPacket.createInteractionPacket(
                boat, false, InteractionHand.MAIN_HAND));
    }

    private void checkSeats(int first, ServerPlayer outside) {
        require(boat.getPassengers().equals(players.subList(first, first + 6)),
                "unexpected passenger list " + boat.getPassengers());
        require(boat.getControllingPassenger() == players.get(first), "unexpected driver");
        require(!outside.isPassenger(), "overflow rider " + name(outside));
    }

    private void checkReplies(int first) {
        var driver = players.get(first);
        var cohort = players.subList(first, first + 6);
        for (var player : cohort) {
            int count = inputs.getOrDefault(player, 0);
            require(count >= 10, "missing riding input from " + name(player) + " count=" + count);
        }
        int moves = vehicleMoves.getOrDefault(driver, 0);
        require(moves >= 10, "missing vehicle packets from " + name(driver));
        for (int i = 1; i < cohort.size(); i++) {
            var delta = cohort.get(i).position().subtract(cohort.get(i - 1).position());
            require(Math.abs(delta.horizontalDistance() - 0.6) < 0.01, "unexpected seat spacing " + delta);
        }
        System.out.println("BIGGERBOATS_RIDERS " + cohort.stream().map(p -> name(p) + "=" + inputs.get(p)).toList()
                + " vehicle=" + name(driver) + "=" + moves + " spacing=0.6");
        inputs.clear();
        vehicleMoves.clear();
    }

    private static String name(ServerPlayer player) {
        return player.getGameProfile().getName();
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
