import os
from pathlib import Path


RECIPE = (
    "La Vie Est Belle-inspired perfume (20 g)\n"
    "Use alcohol-soluble accords. Check each one's share of the 20 g batch "
    "against its supplier's fine fragrance limit.\n"
    "Perfumer's alcohol is flammable. Work with good ventilation, away from flames and sparks.\n"
    "Set a 30 mL glass spray bottle on a 0.01 g scale. Zero the scale before each addition.\n"
    "Weigh in 0.38 g praline, 0.26 g vanilla, 0.18 g patchouli and 0.13 g tonka. "
    "Add 0.35 g iris, 0.18 g orange blossom and 0.12 g jasmine.\n"
    "Swirl, then add 18.40 g perfumer's alcohol for an 8% blend by weight. "
    "Cap tightly, swirl again and age for 2 weeks.\n"
    "Store capped in a cool, dark place. Patch-test on a small area of skin before wearing.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
