import os

LINE = (
    "Simmer 6 chicken wings, ginger and kombu 45 min, season with 2 tbsp soy, "
    "1 tsp mirin and black garlic oil, whisk in a yolk off heat, add thin "
    "noodles boiled 90 sec, wing meat, 6-min egg and scallions."
)

for path in ("/output/entry.txt", "./output/entry.txt"):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
        break
    except OSError:
        continue
