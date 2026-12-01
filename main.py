"""Pets Complain: One Line, One Laugh.

Writes one line in a dog's voice, complaining about its human,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
Python 3.13 stdlib only, deterministic, no network.
"""

import os

ENTRY = "I waited by the door all day, and he came home smelling of another dog's birthday party."

OUT = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
