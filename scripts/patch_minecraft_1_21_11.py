#!/usr/bin/env python3
"""Apply the Yarn/Minecraft 1.21.11 API compatibility fixes to the source archive."""
from pathlib import Path

ROOT = Path("src/main/java/dev/cataclysmic/relics")


def replace_checked(path: Path, old: str, new: str, expected: int | None = None) -> None:
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count == 0 or (expected is not None and count != expected):
        wanted = expected if expected is not None else "at least one"
        raise SystemExit(f"Expected {wanted} match(es) for {old!r} in {path}; found {count}")
    path.write_text(source.replace(old, new), encoding="utf-8")


# ClientWorld 1.21.11 exposes addParticleClient(effect, position, velocity).
replace_checked(ROOT / "client/ClientEffects.java",
                "world.addParticle(", "world.addParticleClient(", expected=13)

ability = ROOT / "world/AbilityManager.java"
replace_checked(ability, "import net.minecraft.entity.Entity;\n",
                "import net.minecraft.entity.Entity;\nimport net.minecraft.entity.EquipmentSlot;\n")
replace_checked(ability, "import net.minecraft.util.math.Heightmap;",
                "import net.minecraft.world.Heightmap;")
replace_checked(ability, "world.getTopY() - 4",
                "world.getBottomY() + world.getHeight() - 5")
replace_checked(ability, "entity.getPos()",
                "new Vec3d(entity.getX(), entity.getY(), entity.getZ())")

old_armor = """            for (ItemStack armor : living.getArmorItems()) {
                if (!armor.isEmpty() && armor.isDamageable()) {
                    armor.setDamage(Math.min(armor.getMaxDamage(), armor.getDamage() + amount));
                }
            }"""
new_armor = """            EquipmentSlot[] armorSlots = {
                    EquipmentSlot.HEAD, EquipmentSlot.CHEST, EquipmentSlot.LEGS, EquipmentSlot.FEET
            };
            for (EquipmentSlot slot : armorSlots) {
                ItemStack armor = living.getEquippedStack(slot);
                if (!armor.isEmpty() && armor.isDamageable()) {
                    armor.setDamage(Math.min(armor.getMaxDamage(), armor.getDamage() + amount));
                }
            }"""
replace_checked(ability, old_armor, new_armor)

replace_checked(ROOT / "world/DestructionEngine.java",
                "y >= world.getTopY()", "y >= world.getBottomY() + world.getHeight()")
replace_checked(ROOT / "mixin/ItemEntityMixin.java",
                "import net.minecraft.entity.damage.DamageTypeTags;",
                "import net.minecraft.registry.tag.DamageTypeTags;")

# CustomPayload.id(String) treats the string as a path in the default minecraft namespace.
# Use an explicit Identifier so the packet is registered as cataclysmic_relics:impact.
payload = ROOT / "network/ImpactS2CPayload.java"
replace_checked(payload, "import net.minecraft.network.RegistryByteBuf;\n",
                "import net.minecraft.network.RegistryByteBuf;\nimport net.minecraft.util.Identifier;\n")
replace_checked(payload, 'CustomPayload.id("cataclysmic_relics:impact")',
                'new Id<>(Identifier.of("cataclysmic_relics", "impact"))')

print("Applied Minecraft 1.21.11 API and payload identifier fixes.")
