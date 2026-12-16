"""Write one original Mahogany Teakwood-inspired candle recipe."""

from pathlib import Path

RECIPE = """Mahogany Teakwood-Inspired Kitchen Candle (original blend)
An original inspired-by recipe from public notes only - rich mahogany, black teakwood, dark oak, frosted lavender - not the proprietary formula.

Makes one 200g candle in a 7.5cm-wide glass jar.
- 182g coconut-soy wax
- 18g fragrance oils total (10% of wax): 7g mahogany, 5g black teakwood, 4g dark oak, 2g frosted lavender
- ECO 8 cotton wick, stuck centred to the jar base

1. Melt wax in a heatproof jug in a water bath to 75°C; never over direct heat.
2. Off the heat, cool to 65°C, add fragrance, stir gently 2 minutes.
3. Pour slowly at 60°C down the jar side. Hold the wick centred with a peg across the top.
4. Cool undisturbed 24 hours at room temperature, away from drafts. Trim wick to 5mm.
5. Cure 10–14 days before the first burn for proper scent throw.

Safety: never leave a lit candle unattended; burn max 4 hours at a time and stop with 1cm of wax left.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
