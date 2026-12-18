package tempeststudios.biggerboats;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.List;
import java.util.Set;
import org.objectweb.asm.tree.ClassNode;
import org.spongepowered.asm.mixin.extensibility.IMixinConfigPlugin;
import org.spongepowered.asm.mixin.extensibility.IMixinInfo;
import org.spongepowered.asm.service.MixinService;

/** Select the installed package before Mixin attempts to resolve either named target. */
public final class BoatTargets implements IMixinConfigPlugin {
    public static final String ORIGINAL = "net.minecraft.world.entity.vehicle.AbstractBoat";
    public static final String MOVED = "net.minecraft.world.entity.vehicle.boat.AbstractBoat";
    private String target;

    @Override
    public void onLoad(String mixinPackage) {
        boolean original = present(ORIGINAL);
        boolean moved = present(MOVED);
        if (original == moved) {
            throw new IllegalStateException("Expected exactly one AbstractBoat class");
        }
        target = moved ? MOVED : ORIGINAL;
    }

    private static boolean present(String name) {
        try {
            // Read bytes only. Loading the Java class here would run ahead of the mixin.
            return MixinService.getService().getBytecodeProvider().getClassNode(name) != null;
        } catch (ClassNotFoundException missing) {
            return false;
        } catch (IOException failure) {
            throw new UncheckedIOException(failure);
        }
    }

    @Override
    public boolean shouldApplyMixin(String targetClassName, String mixinClassName) {
        return targetClassName.equals(target);
    }

    @Override public String getRefMapperConfig() { return null; }
    @Override public List<String> getMixins() { return List.of(); }
    @Override public void acceptTargets(Set<String> mine, Set<String> others) {}
    @Override public void preApply(String name, ClassNode node, String mixin, IMixinInfo info) {}
    @Override public void postApply(String name, ClassNode node, String mixin, IMixinInfo info) {}
}
