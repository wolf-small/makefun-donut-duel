"""Write the Donut Duel recipe to /output/entry.txt.

Stdlib only. Honors MAKEFUN_OUTPUT_DIR; never chmods/removes the
output directory itself; chmods only the written file (0644).
"""

import os
from pathlib import Path

RECIPE = """Brown-Butter Maple Ring Donuts (makes 12)

Dough: 360g bread flour, 7g instant yeast, 50g caster sugar, 1 tsp fine salt, 180ml warm whole milk (40°C), 1 large egg + 1 yolk, 40g soft unsalted butter, 1 tsp vanilla extract, 1L neutral oil for frying.
Maple glaze: 120g icing sugar, 3 tbsp maple syrup, 2 tbsp brown butter, 1 tbsp warm milk, pinch of salt; 30g toasted pecans, chopped.

1. Whisk flour, yeast, sugar, salt. Add milk, egg, yolk, vanilla; knead 8 min until smooth.
2. Knead in butter 3 min until elastic. Cover; rise 60-75 min until doubled.
3. Roll dough 1.5cm thick; cut 12 rings (8cm cutter, 3cm hole). Rest 30 min until puffy.
4. Heat oil to 175°C. Fry 2-3 at a time, 60-75 sec per side, until deep golden. Drain on paper.
5. Brown butter 2 min until nutty; whisk glaze ingredients until smooth.
6. Dip warm donuts in glaze, sprinkle pecans. Set 10 min. Eat same day.
Tip: keep oil at 175°C between batches; below 170°C the donuts soak up oil."""

def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    os.chmod(entry, 0o644)

if __name__ == "__main__":
    main()
