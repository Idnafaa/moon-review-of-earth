"""The Moon files a one-line review of Earth.

Five candidate lines were drafted in the Moon's voice -- old, patient,
and only mildly passive-aggressive about four billion years of service:

1. "Four billion years I've hauled your oceans in and out; you call me
   romantic only on the nights your own lights fail."
2. "Lovely oceans -- I move them twice a day. Shame the tenants floodlit
   the nursery, then photographed me through the glare."
3. "Three stars: I pull your seas, steady your tilt, and still get blamed
   for werewolves, madness, and your ex texting at 2 a.m."
4. "After four billion years of tides and showing you one face, you left
   footprints in my dust and called it a giant leap -- for you."
5. "I hauled your oceans for four billion years; you stared back once,
   left footprints, then built lights bright enough to forget me."

Line 5 wins: it stacks three things only the Moon would notice (the
tides it pulls, being stared back at exactly once, and Earth's own
lights outshining it), and the sting lands in the last four words
instead of explaining itself. Line 1 is quotable but softer; line 3 is
funny yet list-like; lines 2 and 4 lean on a single grievance each.
"""

import os
from pathlib import Path

REVIEW = (
    "I hauled your oceans for four billion years; you stared back once, "
    "left footprints, then built lights bright enough to forget me."
)

MAX_CHARS = 140


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def check_gate(text: str) -> None:
    if not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, limit is {MAX_CHARS}")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("review must not contain a link")
    text.encode("utf-8")  # the gate reads the file as UTF-8


def main() -> None:
    check_gate(REVIEW)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(f"wrote {len(REVIEW)}-character review to {target / 'entry.txt'}")


if __name__ == "__main__":
    main()
