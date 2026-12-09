#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry (v2).

Writes one original one-line joke about Wi-Fi passwords to
/output/entry.txt. The joke is fully determined by this file:
nothing is read from the network, the environment, or disk.

v2 rework (copywriter method, 25 candidates + 5-pass edit):
the v1 line turned on the password *sounding* like an outage
report ("NoInternet"). The v2 line turns on the act of asking
itself: the password is "Incorrect", so the answer to "what's
the password?" is simultaneously the password and the verdict
on the question — always literally right, always useless.
Two-level turn instead of one, in fewer characters (71 vs 84).
"""

import os

SETUP = "Our Wi-Fi password is 'Incorrect'"
SNAP = "ask me and I'll be right every time."

JOKE = f"{SETUP} — {SNAP}"


def render() -> str:
    """Return the entry text, exactly as it goes in the file."""
    return JOKE.strip()


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 140 characters, not only whitespace."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 140:
        raise ValueError(f"entry must be at most 140 characters, got {len(text)}")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(render())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
