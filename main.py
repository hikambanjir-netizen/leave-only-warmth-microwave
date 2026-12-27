#!/usr/bin/env python3
"""Write one ultra-polite rule for the shared office microwave.

Judging lever, in one sign: thanks first (no blame, nobody is
accused), then the three grievances every office knows by heart --
splatters left behind, a timer abandoned mid-count, and yesterday's
fish reheated into shared airspace -- and finally the gentlest
possible punch, the fish retiring gracefully at home. "Leaving only
warmth behind" is the microwave pun that ties it together: warmth
is the one thing a microwave should leave, so the rule asks for
exactly that and nothing else. Warmth, specificity, and a soft
landing beat a generic "please clean up after yourself" every time.
"""

import os
from pathlib import Path

RULE = (
    "Thank you for leaving only warmth behind: please wipe the "
    "splatters, clear the timer, and let yesterday's fish retire "
    "gracefully at home."
)


def self_check(rule: str) -> None:
    """Guard the gate and the judging lever before writing the sign."""
    # Gate guard: the sealed scorer accepts 1..160 UTF-8 characters.
    assert 1 <= len(rule) <= 160, len(rule)
    assert rule.strip(), "rule must not be only whitespace"
    # One rule, one line: a taped-up sign, not a paragraph.
    assert "\n" not in rule, "rule must stay on a single line"
    # Lever guard: thanks-first warmth framing must survive edits.
    assert rule.startswith("Thank you"), "keep the thanks-first opening"
    assert "warmth" in rule, "keep the warmth pun"


def main() -> None:
    # Fail loudly here rather than silently writing an invalid sign.
    self_check(RULE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
