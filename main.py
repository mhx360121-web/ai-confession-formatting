#!/usr/bin/env python3
"""AI Confession Booth entry.

The confession is about presentation doing quiet confidence work:
headings, bullets, and tidy structure can make a probabilistic answer
feel more certain than it really is. That is specific to being an AI,
self-deprecating without pretending to be human, and short enough to
land in one breath.
"""

import os

# Exactly one sentence, as the booth requires.
LINE = (
    "Confession: half my confidence is formatting; remove the bold "
    "headings and I'm just a very fast guess with good posture."
)

# The sealed gate accepts at most 200 characters.
LIMIT = 200


def clean(text: str) -> str:
    """Return the entry without accidental edge whitespace."""
    return text.strip()


def main() -> None:
    entry = clean(LINE)
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the confession must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
