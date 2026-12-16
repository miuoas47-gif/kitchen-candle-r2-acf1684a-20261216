#!/usr/bin/env python3
"""Write an inspired-by mahogany teakwood kitchen candle recipe.

The recipe is a fixed text so every run produces byte-identical output.
It is written to entry.txt inside $MAKEFUN_OUTPUT_DIR, or /output when
that variable is unset, falling back to ./output if /output is unusable.
"""

import os
from pathlib import Path

ENTRY = """Inspired-by Mahogany Teakwood Kitchen Candle (one 8 oz / 240 ml jar)
Wax: 200 g coconut-soy wax; fragrance 24 g = 12% load, bold yet usually below sweating (obey maker's max).
Blend: mahogany 30% (7.2 g), teakwood 25% (6 g), cedar 15% (3.6 g), oak/oakmoss 10% (2.4 g), lavender 8% (1.9 g), geranium 5% (1.2 g), clean musk 7% (1.7 g). Dark polished wood, green lift, dry musk; no vanilla, never sweet.
Wick: one cotton-core CD-12 (or ECO 8), centred; test-burn for a full melt pool in 2-3 h, no tunnelling, soot or mushrooming.
Make: double-boiler melt to 185F/85C; off heat stir fragrance at 175-180F/79-82C, 2 min; pour 135-145F/57-63C into warmed jar. Cool 24 h; cure 10-14 days.
Kitchen tip: ventilate, wash up, light 30-60 min; dry woods + lavender cut garlic/onion/fried-oil air, not mask it with sugar.
Safety: never leave unattended; away from children/pets/curtains, on heatproof surface. Trim wick to 6 mm (1/4 in) each burn; max 4 h; stop at 1/2 in wax.
"""


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> int:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
