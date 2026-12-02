"""Pitch the 1 kg High-Protein Pizza — entrypoint.

Writes the pitch (one paragraph) to the entry output file.
"""
import os

# The pitch: one paragraph that sells a kilo of pizza.
LINE = (
    "THE 1-KG PROTEIN PIZZA: one full kilo of pizza carrying 120 g of protein. "
    "The trick is the base — Greek yogurt and self-raising flour kneaded into a crust "
    "that eats like bread but counts like a shake — loaded with low-fat mozzarella, "
    "chicken breast, turkey ham and a tomato sauce blended with cottage cheese. "
    "It slices into eight, meal-preps for four days, and costs less per serving than "
    "two protein bars. Bake it once, and your cut, your bulk and your pizza night "
    "stop arguing with each other."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
