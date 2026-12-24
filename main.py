"""Write the beginner Santal-33-inspired recipe to /output/entry.txt."""

import os

ENTRY = (
    "Santal-33-inspired, 100 g batch: perfumer's alcohol 80 g, sandalwood "
    "oil 5 g, cedarwood 3 g, ambroxan 2 g, cypriol (papyrus) 1.5 g, orris "
    "butter 1.2 g, leather accord 1 g, cardamom 0.8 g, violet leaf absolute "
    "0.3 g, dipropylene glycol 5.2 g. Dissolve ambroxan and orris in the "
    "glycol with gentle warmth, stir in the oils, then add alcohol slowly. "
    "Bottle in dark glass, shake daily, macerate 4-6 weeks somewhere cool and dark, "
    "then rest a week before wearing. Patch-test on your inner elbow first; "
    "stop if it itches or burns. Flammable - keep from flame, eyes and children."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
