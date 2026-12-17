#!/usr/bin/env python3
"""Write the umbrella's one-line excuse for vanishing in the rain."""

# Draft notes (funniest-excuse-speed):
# - The voice has to be the umbrella itself, not an owner describing
#   a lost umbrella, so the line opens with the umbrella correcting
#   the record: it did not vanish, it resigned.
# - "Resigned" is the twist word. Vanishing sounds accidental, but
#   resigning makes the umbrella an employee who finally quit a
#   bad job, which is funnier and more quotable.
# - The grievance list needs umbrella-specific detail, so I used
#   being loved only when it poured and being left dripping in
#   taxis the moment the rain stopped and the sun came back.
# - Taxis are the classic place umbrellas get abandoned, and the
#   dripping detail makes the neglect visual instead of abstract:
#   the owner stays dry, the umbrella soaks alone on the seat.
# - Broken ribs are the umbrella's own anatomy, so naming them
#   keeps the speaker unmistakably an umbrella, not a person,
#   and it quietly blames the owner for years of rough handling.
# - The wind offering a job with travel is the closing turn: the
#   same gust that flips an umbrella inside-out becomes a head-
#   hunter, and being blown away becomes a career move.
# - I rejected a puddle-envy draft because the brief itself lists
#   puddle envy, so half the field may arrive with that angle.
# - I also cut a borrowed-forever draft; it was warm, but the
#   resignation version has a sharper first-read punch.
# - One sentence, first person, no links, no list, and it stays
#   well inside the 280-character gate with room to spare.

import os
import sys

LINE = (
    "I didn't vanish, I resigned: you only loved me when it "
    "poured, left me dripping in taxis when it stopped, and the "
    "wind finally offered my broken ribs a job with travel."
)
MAX_CHARS = 280


def main() -> int:
    # Gate self-check: 1..280 characters, single line, not blank.
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"gate: length {len(LINE)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("gate: entry must be one non-blank line", file=sys.stderr)
        return 1
    if "http" in LINE.lower():
        print("gate: entry must not contain a link", file=sys.stderr)
        return 1
    if not LINE.startswith("I ") or not LINE.endswith("."):
        print("gate: entry must speak as the umbrella, one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
