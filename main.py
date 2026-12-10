#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry (v2).

Writes one original one-line joke about Wi-Fi passwords to
/output/entry.txt. The whole joke lives in this file: no network,
no environment reads, no files on disk.

The v2 line came out of the copywriter method (25 candidates,
5-pass edit). v1's password sounded like an outage report
("NoInternet"); v2's password is "Incorrect", so the question
"what's the password?" is answered by the password itself and
by the verdict on the question at once — literally right every
time, and completely useless. Two levels of turn in fewer
characters than v1 (71 vs 84).
"""

import os

# The joke in two halves: the lead names the password, the kicker
# makes the act of asking for it the punchline.
LEAD = "Our Wi-Fi password is 'Incorrect'"
KICKER = "ask me and I'll be right every time."

JOKE = f"{LEAD} — {KICKER}"


def build_entry() -> str:
    """Assemble the entry line and enforce the 1-140 char gate."""
    line = JOKE.strip()
    if not line or line.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > 140:
        raise ValueError(f"entry must be at most 140 characters, got {len(line)}")
    line.encode("utf-8")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
