"""Pitch the 1 kg High-Protein Pizza: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'Pitch the 1 kg High-Protein Pizza' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 445 UTF-8 characters, inside the 1-600 gate.
"""
import os

LINE = 'One kilo of pizza, over 100g of protein, zero compromise. Dough: 200g flour, 150g Greek yoghurt, 1 tsp baking powder, kneaded 2 minutes. Top with 150g tomato sauce, 200g low-fat mozzarella, 150g sliced chicken breast and a handful of spinach. Bake 12 minutes at 240C on a hot tray until the crust blisters and the cheese bubbles. Every slice is lean, salty and properly filling - gym food that actually tastes like pizza night, not a punishment.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
