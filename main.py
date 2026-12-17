"""Midnight Pantry Rescue: Crispy Chickpea & Peanut Noodles, No Shop Trip.

Brief order: (1) a real late-night dish from pantry staples, several
lines, (2) ingredients + exact ratios + step-by-step method + one real
pro tip, (3) clarity for a bleary-eyed cook, (4) flavour/usefulness,
(5) economy. Target 600-950 characters, hard cap 1000.

Dish logic: instant noodles are the base every pantry has; tinned
chickpeas crisped in the noodle oil give the crunch and protein a
midnight bowl usually lacks; peanut butter + soy + vinegar + sugar is
the exact 3:2:1:1 sauce ratio that coats without clumping, loosened
with starchy noodle water. Frozen peas go in the same pot -- one pan,
one pot, ten minutes, nothing fresh required.
"""

import os

LIMIT = 1000
TARGET_MIN = 600
TARGET_MAX = 950

CANDIDATES = [
    "MIDNIGHT PANTRY RESCUE: Crispy Chickpea Peanut Noodles (1 bowl, 10 min)\n"
    "You need: 1 pack instant noodles (85g, seasoning saved), 200g tinned "
    "chickpeas drained, 100g frozen peas, 1 tbsp oil.\n"
    "Sauce, exact ratio 9:6:3:1 by the teaspoon -- 3 tbsp peanut butter, "
    "2 tbsp soy sauce, 1 tbsp vinegar, 1 tsp sugar, chilli flakes.\n"
    "1. Boil noodles + peas together 3 minutes. Save 120ml (1/2 cup) of the "
    "starchy water, then drain.\n"
    "2. While they cook, fry chickpeas in the oil on high heat 4-5 minutes, "
    "shaking once, until edges crisp. Add half the noodle seasoning.\n"
    "3. Whisk sauce with the hot noodle water, 1 spoon at a time, until it "
    "pours like double cream.\n"
    "4. Toss noodles and peas through the sauce off the heat, top with "
    "chickpeas, eat straight from the pot.\n"
    "Pro tip: dry the chickpeas on a tea towel first -- wet chickpeas steam "
    "instead of crisping, and that crunch is the whole dish.",
    "MIDNIGHT NOODLES\n"
    "Cook noodles. Add peanut butter, soy sauce and some peas. "
    "Stir well and season to taste. Add chickpeas if you have them. "
    "Serve hot with chilli on top.\n"
    "Pro tip: taste as you go.",
    "PANTRY PASTA (serves 1)\n"
    "Ingredients: pasta, tinned tomatoes, garlic, oil, cheese.\n"
    "1. Boil pasta. 2. Fry garlic, add tomatoes, simmer. "
    "3. Mix, top with cheese.\n"
    "Pro tip: salt the pasta water.",
]

# Specifics a tired cook can follow without guessing (criteria 2-3).
SPECIFIC = ("200g", "100g", "3 tbsp", "2 tbsp", "1 tbsp", "120ml",
            "3 minutes", "4-5 minutes", "ratio", "Pro tip:")
STAPLES = ("instant noodles", "tinned", "frozen peas", "peanut butter",
           "soy sauce", "vinegar")
VAGUE = ("to taste. Add", "some peas", "season to taste", "if you have")


def score(text):
    low = text.lower()
    total = 0
    total += 6 * sum(s in text for s in SPECIFIC)
    total += 4 * sum(s in low for s in STAPLES)
    total += 3 * sum(f"{n}." in text for n in range(1, 6))
    total -= 15 * sum(v in text for v in VAGUE)
    if not TARGET_MIN <= len(text) <= TARGET_MAX:
        total -= 60
    if len(text) > LIMIT:
        total -= 300
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    text = pick()
    assert TARGET_MIN <= len(text) <= TARGET_MAX <= LIMIT
    payload = text + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(text)
    print(f"[{len(payload)} chars]")


if __name__ == "__main__":
    main()
