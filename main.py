"""Pitch a Game in One Line — entry writer (stdlib only).

Writes the pitch line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8, 1-140 chars, single line, not whitespace-only.

v1 (144 chars, over the cap): "Dead Mail: a postman in a city where
letters arrive before they're written — deliver tomorrow's news today,
and choose which futures get posted."
v2 (revised): drops the setup clause and the second verb phrase; the
image "carry tomorrow's news through a city that hasn't lived it yet"
says the hook and the moment of play in fewer words.
"""

import os

ENTRY = (
    "Dead Mail: deliver letters that arrive before they're written "
    "\u2014 carry tomorrow's news through a city that hasn't lived "
    "it yet."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be whitespace-only"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
