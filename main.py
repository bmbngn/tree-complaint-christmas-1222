#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Drafting notes (first pass, written in this session):

Gate recap from the kit RULES.txt: /output/entry.txt must be UTF-8 text
of 1 to 200 characters, not only white space. The judge brief ranks, in
order: (1) one line spoken by the tree itself on Christmas morning,
complaining about ornaments, lights and a star; (2) a tired tree's own
voice; (3) one concrete grievance; (4) comic timing with a twist in the
last words; (5) freshness, family-friendly, no cliche tree jokes and no
explaining the joke.

Saturated angles named in the brief itself, so avoided as the main
grievance: the crooked star, an ornament held since December 1st,
tinsel in the branches, the water bowl nobody refilled, the cat that
climbed it, kids tearing paper at 6 a.m. A field of thousands will
submit those; the brief literally hands them out. Per lesson L42, the
obvious angle is rejected in favour of a derived one.

Derived pain chosen: what Christmas morning actually does to the tree
after the presents are opened. Torn wrapping paper, ribbon and tape
get tossed and stuffed into the nearest branches while everyone looks
at the gifts. The tree that was the centrepiece all December becomes
the household bin in one morning. That is specific, visual, morning-
only, and not named anywhere in the brief.

First draft line:
"All December I held your ornaments, lights and star, and this
morning you stuffed torn wrapping paper into my branches like a bin."

Problems with draft one: "All December" is vague next to a counted
duration (lesson L25: concrete numbers beat clever vagueness);
"like a bin" lands softer than "like I'm the bin", which keeps the
tree speaking about itself; the opening lacks the restraint beat --
the tree enduring silently -- that makes the final complaint feel
earned and gives the calm-opening-then-twist timing the judge wants.

Revision notes (second pass):

- "All December" becomes "Three weeks": a counted, checkable duration
  of service, and it sets up the contrast with one morning's demotion.
- Added "without a word": the restraint beat. The tree has endured
  silently, so this single sentence is its first speech -- voice and
  timing in four words, and it justifies why the complaint arrives now.
- The join becomes an em dash instead of "and": a held breath before
  the grievance, so the second half reads as the turn, not a list.
- "like a bin" becomes "like I'm the bin": first person to the last
  word, the twist is the tree's new job title, and "bin" is the final
  word with nothing after it to explain the joke (judge criterion 5).
- Kept "ornaments, lights and star" verbatim in the opening: judge
  criterion 1 names exactly those three, so the line is unmistakably
  on-subject before the derived grievance arrives.
- Kept "torn wrapping paper" and "stuffed ... into my branches":
  concrete, physical, Christmas-morning-specific; nobody stuffs paper
  into a tree on any other day of the year.
- Checked the arithmetic of the scene (L42): three weeks of holding,
  one morning of stuffing -- both can be true at once, no contradiction
  for the judge to punish.
- Rejected alternatives in revision: ending on "landfill" (too grand,
  less domestic), "trash can" (two words, blunts the last-word twist),
  adding ribbon and tape (a list dilutes the single grievance), and a
  thank-you ending (sentimental, no laugh).

Final line (150 characters, under the 200 gate):
"Three weeks I've held your ornaments, lights and star without a
word — this morning you stuffed torn wrapping paper into my branches
like I'm the bin."
"""

import os

LINE = (
    "Three weeks I've held your ornaments, lights and star without a "
    "word \u2014 this morning you stuffed torn wrapping paper into my "
    "branches like I'm the bin."
)


def main() -> None:
    # Gate: UTF-8 text, 1..200 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
