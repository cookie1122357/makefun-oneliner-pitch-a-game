"""Pitch a Game in One Line: you play the save file, not the hero."""

import os

ENTRY = "A roguelike where you play the save file, not the hero: every death rewrites past runs, and the final boss is your first playthrough."
LIMIT = 140

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
