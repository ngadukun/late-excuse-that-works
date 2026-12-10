#!/usr/bin/env python3
"""Write the one-line late excuse to entry.txt.

The whole entry is a single sentence. The joke needs a culprit
nobody can argue with, so the cat gets the job: it is not blocking
the shoes out of malice, it is working the door.
"""

import os
from pathlib import Path

# Final wording: "tiny" sets the scale, and checking the list
# twice makes the rejection feel official rather than accidental.
EXCUSE = (
    "Sorry I'm late — my cat sat on both my shoes like a tiny "
    "bouncer and, after checking the list twice, decided I wasn't on it."
)

MAX_CHARS = 200


def output_dir() -> Path:
    """Return where entry.txt belongs.

    The grader sets MAKEFUN_OUTPUT_DIR and mounts this repo
    read-only, so that variable wins. When it is absent (a local
    run), fall back to the folder this script lives in, never to
    the current working directory.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "the entry must stay on one line"
    assert len(line) <= MAX_CHARS, "the entry must fit the cap"
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
