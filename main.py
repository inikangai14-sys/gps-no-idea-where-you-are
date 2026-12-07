#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR when the driver sets it).

Standard library only: the grader container provides nothing else.
"""

import os
import sys

# The joke, spoken by the GPS itself. The calm navigation voice opens
# with a perfectly ordinary instruction, then quietly confesses that it
# is guessing too — "at this point" doing double duty as both "at this
# stage of the trip" and "at this spot on the map".
JOKE = "In 200 metres, turn left. Or don't. At this point, I'm just guessing too."


def main() -> int:
    # Fail loudly instead of silently writing an invalid entry: the
    # sealed gate only accepts UTF-8 text of 1-200 characters.
    if not (1 <= len(JOKE) <= 200 and JOKE.strip()):
        raise SystemExit("JOKE fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
