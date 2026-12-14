#!/usr/bin/env python3
"""Write one funny one-line late excuse to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 I waved back at a stranger who wasn't waving "
    "at me, so I had to stay and finish the friendship I'd accidentally started."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
