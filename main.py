"""Write the Kitchen Perfumery Bleu entry text to /output/entry.txt."""

import os

ENTRY = """Blue Kitchen Perfume (inspired-by, makes 50.0 g)
Top: lemon oil 2.4 g, mint oil 0.5 g.
Heart: grapefruit oil 2.1 g, ginger oil 1.0 g.
Base: cedarwood oil 2.0 g, sandalwood oil 1.7 g, incense oil 0.3 g.
Plus perfumer's alcohol 40.0 g. Oils total 10.0 g; batch 50.0 g.
Mix: put base oils in a clean glass bottle on a kitchen scale, add heart, then top, swirling after each. Pour in the alcohol slowly and cap.
Macerate 14 days in a cool, dark cupboard; shake gently once a day for the first week, then leave still. Rest 2 days, strain through a coffee filter into a spray bottle, and store away from heat and sunlight.
Patch test: dab a little finished perfume on your inner elbow, wait 24 hours, and do not use it if skin reddens or itches.
"""

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
