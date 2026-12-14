"""The Funniest One-Line Late Excuse.

Writes one single-sentence late excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry I'm late — I waved at a stranger who wasn't waving at me, "
    "then had to serve a full fake-friendship sentence before escaping."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 160, len(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
