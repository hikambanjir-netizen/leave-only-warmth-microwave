#!/usr/bin/env python3
"""Write one ultra-polite rule for the shared office microwave.

The sign leads with thanks, names the three grievances every office
knows (splatters left behind, a timer abandoned mid-count, and
yesterday's fish reheated into shared airspace), and ends on the
gentlest possible punch: the fish retires gracefully at home.
"Leave only warmth behind" is the microwave pun that ties it
together -- warmth is the one thing a microwave should leave.
"""

import os
from pathlib import Path

RULE = (
    "Thank you for leaving only warmth behind: please wipe the "
    "splatters, clear the timer, and let yesterday's fish retire "
    "gracefully at home."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1..160 UTF-8 characters.
    # Fail loudly here rather than silently writing an invalid sign.
    assert 1 <= len(RULE) <= 160, len(RULE)
    assert RULE.strip(), "rule must not be only whitespace"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
