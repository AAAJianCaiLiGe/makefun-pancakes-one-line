"""Write the one-line pancake recipe entry to /output/entry.txt.

The recipe is a single sentence under 200 characters: exact dry and wet
measures, a lumpy rested batter for lift, the bubble cue for flipping,
and a brown-butter maple finish.
"""

import os

LINE = (
    "Mix 1c flour, 2tsp baking powder, 1/2tsp soda, pinch salt, 3/4c buttermilk, "
    "1 egg, 2tbsp melted butter; rest lumpy 10min, fry 1/4c scoops med-low till "
    "bubbles pop, flip 1min, add brown-butter maple."
)

def main() -> None:
    """Create the output directory and write the recipe line."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
