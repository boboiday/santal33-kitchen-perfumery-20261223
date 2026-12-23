#!/usr/bin/env python3
"""Write the beginner Santal-style perfume recipe to /output/entry.txt."""

import os

ENTRY = """Kitchen-Table Santal (100g batch)
Weigh into a clean glass bottle: perfumer's alcohol 78g, sandalwood fragrance oil 6g, ambroxan powder 5g, iris fragrance oil 3g, leather fragrance oil 2g, cedarwood oil 2g, papyrus fragrance oil 2g, violet fragrance oil 1g, cardamom oil 1g. Total: 100g.
1. Add ambroxan to the alcohol first; stir until fully dissolved.
2. Add sandalwood, leather, cedarwood and papyrus, then iris and violet, and cardamom last. Stir gently for one minute.
3. Cap, label with the date, and macerate in a dark, cool cupboard for 4 weeks, shaking gently every few days. Rest one more week, then filter through a coffee filter into a spray bottle.
Expect creamy sandalwood, powdery iris, then dry leather; if it feels too strong, use more alcohol next batch.
Patch test first: spray a small patch on your inner elbow or wrist and wait 24 hours before wider use; stop if it itches or reddens. Keep away from flame and eyes. Do not ingest.
"""


GRAMS = [78, 6, 5, 3, 2, 2, 2, 1, 1]  # alcohol + 8 fragrance ingredients


def main() -> None:
    assert sum(GRAMS) == 100, "ingredient grams must total 100g"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 1000, "entry must fit the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
