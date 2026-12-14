#!/usr/bin/env python3
"""The alarm clock's excuse, in its own voice.

Prints exactly one line: the clock's defense for supposedly not
waking its owner. The gate is asserted in code before printing.
"""

ENTRY = (
    "In my defense, I rang at 7:00 — you stared me dead in the "
    "digits, hit snooze nine times, and somehow I'm the unreliable one."
)


def main() -> None:
    # Gate: a single line, 1 <= len < 160, no newline anywhere.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) < 160, f"entry is {len(ENTRY)} chars, gate is <160"
    print(ENTRY)


if __name__ == "__main__":
    main()
