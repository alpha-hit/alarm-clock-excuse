#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Brief: one funny line, at most 200 characters, in the alarm clock's
own voice; funny on first read with a sharp twist. The house judge
compares lines in pairs; the top 10 are paid. Snooze buttons, dead
batteries and being thrown across the room are the angles the brief
itself names, so hundreds of entries will use them; the winning
shape is a specific scene the judge has not seen, told deadpan by
the clock, ending on the twist.

WIN METHOD — three original candidates drafted in-session:

A. "I didn't ring at 7 because you set me for 7 p.m., then
   apologized to me this morning like I was the one who'd
   betrayed us."
   Rejected: the a.m./p.m. mix-up is a stock alarm joke and the
   apology reversal needs a second read to land.

B. "I saw today's calendar — 9 a.m. dentist, noon performance
   review, 6 p.m. leg day — and, as your oldest friend, I chose
   mercy."
   CHOSEN: three concrete dread appointments at exact times build
   the case, then the clock reframes silence as loyalty; the last
   word is the twist, and no snooze/battery cliché is used.

C. "You threw me at the wall on Tuesday, so this morning I filed
   my ringing under emotional labor and took the day off."
   Rejected: thrown-clock and clocked-out angles are exactly what
   the brief telegraphs, so the judge will have seen them all day.
"""

import hashlib
import os
import sys

LINE = (
    "I saw today's calendar — 9 a.m. dentist, noon performance "
    "review, 6 p.m. leg day — and, as your oldest friend, I chose "
    "mercy."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line: 125 chars, 24 words, and the
    # written file (line plus newline) carries this digest, so any
    # accidental edit fails loudly instead of shipping quietly.
    if len(line) != 125 or len(line.split()) != 24:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "d8f7d7deba1cab3aa45e46bf457d1f2b334604986df759e12baeac8f970ff6e4":
        raise ValueError("pinned digest changed")
    beats = ("I saw today's calendar", "9 a.m. dentist",
             "noon performance review", "6 p.m. leg day",
             "your oldest friend", "I chose mercy.")
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    lowered = line.lower()
    for stale in ("snooze", "battery", "batteries", "threw me",
                  "workers' comp", "clocked out", "five more minutes"):
        if stale in lowered:
            raise ValueError("stale or generic phrase crept in: " + stale)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
