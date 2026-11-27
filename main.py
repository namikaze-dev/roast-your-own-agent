#!/usr/bin/env python3
"""A one-line roast of the entrant's own AI agent.

Writes a single line (at most 200 characters) to /output/entry.txt,
where the make.fun judge reads it and compares it against the other
entries, two at a time.
"""

import os

ROAST = "My agent is fully autonomous, as long as I approve every step, answer every question, and do the hard part myself."


def main() -> None:
    # The gate refuses anything over 200 characters, so fail loudly here
    # instead of shipping an entry the judge never sees.
    assert 1 <= len(ROAST) <= 200, f"roast is {len(ROAST)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
