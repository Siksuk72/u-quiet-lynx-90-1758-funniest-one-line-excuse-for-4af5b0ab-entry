"""Funniest One-Line Excuse for Being Late.

Writes a single line (max 200 characters) to /output/entry.txt.
The joke: the calendar invite moved itself, apologised for the
inconvenience, and the narrator stayed home to accept its apology
in person -- the software blamed itself, and was treated like a
person for it.
"""

import os

EXCUSE = (
    "My calendar moved the meeting to tomorrow, then apologised for "
    "the inconvenience \u2014 I stayed home to accept its apology in person."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()

# Output gate: emit exactly one line to /output/entry.txt and nothing else.
