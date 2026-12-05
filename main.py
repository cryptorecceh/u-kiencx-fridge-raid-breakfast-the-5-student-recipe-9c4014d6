#!/usr/bin/env python3
"""Golden Oat Fritters with Garlicky Yogurt Dip.

Fridge Raid Breakfast entry for make.fun: a cheap, one-pan, 8-minute
high-protein student breakfast. This program writes the recipe text to
``entry.txt`` inside the output directory (``MAKEFUN_OUTPUT_DIR`` when set,
``/output`` otherwise) and can self-check it with ``--check``.

Pure Python standard library only. Deterministic: no network, no clock,
no randomness — the same bytes every run. The entry text lives in the
module-level ``RECIPE`` constant so tooling can import it directly.
"""

import argparse
import os
import sys

RECIPE = """Golden Oat Fritters with Garlicky Yogurt Dip
Crisp oat fritters with melty cheddar inside, dunked in cool garlicky yogurt. One pan, 8 minutes, student cheap.

Fritters: 40g rolled oats, 2 eggs, 20g grated cheddar, 1/2 tsp smoked paprika, salt, black pepper, 1 tbsp oil for frying.
Dip: 150g Greek yogurt, 1 garlic clove, crushed, a pinch of chilli flakes.

1. Heat 1 tbsp oil in a pan over medium-high heat.
2. Beat the eggs, then stir in the oats, cheddar, smoked paprika, salt and black pepper.
3. Spoon 4 fritters into the pan, fry for 3 minutes until golden, then flip and fry for 2 minutes more.
4. Stir the garlic and chilli flakes into the yogurt. Serve the hot fritters with the cool dip.

Protein: ~35g protein per serving (eggs ~12g, yogurt ~15g, oats ~5g, cheddar ~5g).
One pan, 8 minutes, and it costs pennies.
"""


def _has_numbered_steps(text):
    lines = text.splitlines()
    found = [line for line in lines if line[:3] in ("1. ", "2. ", "3. ", "4. ")]
    return len(found) == 4


def run_checks():
    """Verify the 20 required elements of the entry. Returns True if all pass."""
    text = RECIPE
    checks = [
        ("length 1-1000 chars", 1 <= len(text) <= 1000),
        ("not only whitespace", text.strip() != ""),
        ("title present", "Golden Oat Fritters with Garlicky Yogurt Dip" in text),
        ("40g rolled oats", "40g rolled oats" in text),
        ("2 eggs", "2 eggs" in text),
        ("20g grated cheddar", "20g grated cheddar" in text),
        ("1/2 tsp smoked paprika", "1/2 tsp smoked paprika" in text),
        ("salt", "salt" in text),
        ("black pepper", "black pepper" in text),
        ("150g Greek yogurt", "150g Greek yogurt" in text),
        ("1 garlic clove", "1 garlic clove" in text),
        ("chilli flakes", "chilli flakes" in text),
        ("1 tbsp oil", "1 tbsp oil" in text),
        ("4 numbered steps", _has_numbered_steps(text)),
        ("medium-high heat", "medium-high" in text),
        ("3 minutes fry", "3 minutes" in text),
        ("2 minutes flip side", "2 minutes" in text),
        ("8 minutes total", "8 minutes" in text),
        ("~35g protein per serving", "35g protein" in text),
        ("One pan", "One pan" in text),
    ]
    passed = 0
    for label, ok in checks:
        print(("PASS" if ok else "FAIL") + "  " + label)
        passed += 1 if ok else 0
    print("check: %d/%d passed (%d chars)" % (passed, len(checks), len(text)))
    return passed == len(checks)


def output_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR, or /output when unset/empty."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return chosen if chosen.strip() else "/output"


def write_entry():
    """Write RECIPE to <output_dir>/entry.txt, creating dirs as needed."""
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the 20 required elements of the entry and exit",
    )
    args = parser.parse_args(argv)
    if args.check:
        return 0 if run_checks() else 1
    path = write_entry()
    print("wrote %s (%d chars)" % (path, len(RECIPE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
