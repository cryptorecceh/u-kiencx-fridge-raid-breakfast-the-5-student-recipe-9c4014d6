#!/usr/bin/env python3
"""Write one complete student breakfast recipe to /output/entry.txt.

Pure Python standard library, no network, no clock, deterministic.
Run:  python3 main.py [--check]
"""

import argparse
import os
import sys

RECIPE = """GOLDEN OAT FRITTERS WITH GARLICKY YOGURT DIP
Fritters: 40g rolled oats, 2 eggs, 20g grated cheddar, 1/2 tsp smoked paprika, salt, black pepper. Dip: 150g Greek yogurt, 1 garlic clove, chilli flakes. Fry in 1 tbsp oil.
1. Heat the oil in the pan on medium-high. 2. Beat the eggs in the bowl you'll eat from, stir in the oats, cheddar, paprika, salt and pepper. 3. Spoon in 4 rough fritters, flatten, fry 3 min until golden, flip and fry 2 min more. 4. Crush the garlic over the yogurt tub, add chilli and a pinch of salt; serve hot fritters with the dip straight from the tub.
Crisp outside, soft and cheesy inside.
~35g protein per serving (2 eggs ~12g, yogurt ~15g, oats ~5g, cheddar ~5g). One bowl, one pan — and the bowl is your plate, so nothing extra to wash. 8 minutes."""

# Every element the brief requires, checked by --check.
# v4: washing-up attack — eggs beaten in the bowl you eat from ("that
# bowl is your plate"), dip made and served straight from the yogurt tub
# (garlic crushed over it, chilli on top, no extra bowl). Step 4 reworded
# accordingly; "One bowl, one pan — and the bowl is your plate, so nothing
# extra to wash." replaces "One pan, ... cheap as chips." REQUIRED list
# unchanged: "One pan" still matches as a substring of "One bowl, one pan",
# all 20 elements still present, 4 steps, 8 minutes, same amounts/protein.
REQUIRED = [
    "40g rolled oats", "2 eggs", "20g grated cheddar",  # fritter base
    "1/2 tsp smoked paprika",
    "150g Greek yogurt", "1 garlic clove",              # dip
    "1 tbsp oil",                                       # frying
    "1.", "2.", "3.", "4.",                            # numbered steps
    "medium-high", "3 min", "2 min",                    # heat and times
    "~35g protein", "~12g", "~15g", "~5g",              # honest protein
    "8 minutes", "One pan",                             # time and kit
]


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check(text):
    """Self-audit: gate (1-1000 chars, UTF-8, not blank) + every element."""
    problems = []
    if not (1 <= len(text) <= 1000):
        problems.append("length %d outside 1-1000" % len(text))
    if not text.strip():
        problems.append("text is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("not UTF-8: %s" % exc)
    lowered = text.lower()
    for needle in REQUIRED:
        if needle.lower() not in lowered:
            problems.append("missing element: %r" % needle)
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the oat fritter breakfast recipe to entry.txt.")
    parser.add_argument(
        "--check", action="store_true",
        help="audit the recipe (length, elements, determinism) and exit")
    args = parser.parse_args(argv)

    problems = check(RECIPE)
    if args.check:
        print("characters: %d" % len(RECIPE))
        print("bytes: %d" % len(RECIPE.encode("utf-8")))
        print("elements required: %d, missing: %d"
              % (len(REQUIRED), len([p for p in problems
                                     if p.startswith("missing")])))
        if problems:
            for problem in problems:
                print("FAIL: %s" % problem)
            return 1
        print("check: OK")
        return 0
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    print("wrote %s (%d characters)" % (path, len(RECIPE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
