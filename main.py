import os

RECIPE = (
    "Simmer pork bones 6h; season 400ml broth with 30ml soy-mirin tare, "
    "add 90-second alkaline noodles, torched chashu, a 6.5-minute egg and "
    "scallions, then whisk in garlic chashu fat to coat every strand."
)

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
