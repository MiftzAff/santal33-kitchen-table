#!/usr/bin/env python3
"""Entry for make.fun bounty "Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe" (https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce).
Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default ./output/entry.txt). Stdlib only. Run: python3 main.py
"""
import os
TEXT = "Santal-33-inspired, 100 g batch: perfumer's alcohol 80 g, sandalwood oil 5 g, cedarwood 3 g, ambroxan 2 g, cypriol (papyrus) 1.5 g, orris butter 1.2 g, leather accord 1 g, cardamom 0.8 g, violet leaf absolute 0.3 g, dipropylene glycol 5.2 g. Dissolve ambroxan and orris in the glycol with gentle warmth, stir in the oils, then add alcohol slowly. Bottle in dark glass, shake daily, macerate 4–6 weeks cool and dark, then rest a week before wearing. Patch-test on your inner elbow first; stop if it itches or burns. Flammable — keep from flame, eyes and children."
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
