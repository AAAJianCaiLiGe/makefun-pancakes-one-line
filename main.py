import os

LINE = (
    "Mix 1c flour, 2tsp baking powder, 1/2tsp soda, pinch salt, 3/4c buttermilk, "
    "1 egg, 2tbsp melted butter; rest lumpy 10min, fry 1/4c scoops med-low till "
    "bubbles pop, flip 1min, add brown-butter maple."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
