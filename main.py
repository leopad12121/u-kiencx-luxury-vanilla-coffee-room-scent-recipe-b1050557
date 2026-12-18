"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes the selected simmer-pot recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt. It was picked from drafted
candidates and revised once for exact weights and safety.
"""

import os
from pathlib import Path

ENTRY = """VANILLA-COFFEE SIMMER SCENT (one small room, about 2 hours)
You need: 500g water, 25g ground coffee, 1 vanilla pod (3g) split lengthways, 5g cinnamon stick, 20g orange peel, 15g brown sugar, 1g fine salt.
1. Everything into a small saucepan. Bring just to a simmer, never a rolling boil.
2. Lowest heat, lid ajar, 20 minutes. The room fills in about 10.
3. Top up with 100g hot water every 45 minutes; do not let it dry out. Strain and bin after 2 hours.
Scent: warm espresso first, then vanilla cream and spiced orange, like a hotel lobby at breakfast.
Room scent only - never on skin. No oils, no alcohol, nothing flammable."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the selected recipe"
    assert 1 <= len(written) <= 800, "entry length outside the gate"
    print(f"wrote {target} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
