#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes one changelog line to /output/entry.txt: a brutally honest
release note for an everyday habit — leftovers that never get eaten.
Pure Python 3.13 standard library, no network, fully deterministic.

The line is one flat changelog entry: a policy change up front
(expiry dates are now advisory only), then the bug report with its
concrete facts (container #6, two relationships, a lease), and the
punchline last — the container has outlived them all.
"""

import os

# One line, built from its two beats: the release-note policy change,
# then the bug report whose last phrase is the joke. Nothing is
# explained after the punchline.
ENTRY = (
    "v1.9.3 \u2014 Leftover expiry dates are now advisory only. "
    "Bug #7714: container #6 has outlived two relationships "
    "and a lease. [WONTFIX]"
)

# Competition rule: the text must be between 1 and 160 characters.
assert 1 <= len(ENTRY) <= 160, f"ENTRY length {len(ENTRY)} outside 1-160"


def validate_entry(text: str) -> None:
    """Check the entry against the bounty gate before writing it:
    1-160 characters, a single line, not only white space."""
    assert 1 <= len(text) <= 160, f"ENTRY length {len(text)} outside 1-160"
    assert "\n" not in text, "ENTRY must be a single line"
    assert text.strip(), "ENTRY must not be only white space"


def main() -> None:
    validate_entry(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
