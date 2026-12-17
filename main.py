"""Luxury vanilla-coffee room scent from kitchen staples.

Writes a short recipe card to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output when the variable is unset).
"""

import os

TITLE = "Velvet Espresso Vanilla - Room Scent"

INGREDIENTS = [
    "250 ml water",
    "2 tbsp whole coffee beans, lightly cracked",
    "1 tsp vanilla extract (or half a split vanilla pod)",
    "1 tsp dark brown sugar",
    "1 tsp cocoa powder",
    "1 cinnamon stick",
    "2 wide strips of orange peel, pith trimmed",
    "1/8 tsp fine sea salt",
]

STEPS = [
    "Warm everything in a small pan on the lowest heat; never boil.",
    "Simmer gently for 15 minutes, topping up water if it drops.",
    "Rest off the heat 5 minutes, then strain into a heatproof bowl.",
    "Set the bowl in the room; re-warm 10 minutes to refresh. "
    "Never leave the pan unattended; keep the liquid for 2 days, chilled.",
]

SCENT = (
    "Scent: roasted coffee and cocoa under creamy vanilla, cinnamon "
    "warmth, a bright orange lift; salt keeps it grown-up, not sweet. "
    "Room scent only - never on skin."
)


def build_recipe():
    lines = [TITLE, "", "You need: " + "; ".join(INGREDIENTS) + ".", ""]
    for number, step in enumerate(STEPS, start=1):
        lines.append(f"{number}. {step}")
    lines += ["", SCENT]
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = build_recipe()
    assert 1 <= len(text) <= 800, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
