#!/usr/bin/env python3
"""Write a four-line game pitch as plain text to /output/entry.txt.

A four-line pitch for an original game, Glitchborn: you are the last bug in a game the developers keep patching; every run ships a different patch, so the rules, powers and hiding spots change and no two escapes play the same.

394 characters, 77 words, inside the competition gate of 1-800
characters and at most 120 words; exactly four lines, plain UTF-8 text,
no trailing newline. Python 3, standard library only, no network.
"""

import os

TEXT = """Glitchborn
Hook: You are the last bug in a game the developers keep patching, and every patch rewrites the rules of your world.
Core loop: In the first 30 seconds you dodge the new patch, eat a line of code to gain a power, and hide inside a texture the devs forgot.
Why replay: Every run ships a different patch — new rules, new powers, new hiding spots — so no two escapes ever play the same."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert len(TEXT.split()) <= 120, len(TEXT.split())
    assert len(TEXT.splitlines()) == 4, len(TEXT.splitlines())
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
