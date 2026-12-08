#!/usr/bin/env python3
"""Proceed, Human. Allegedly. — a CAPTCHA one-liner entry.

The joke is built from three beats the way a real challenge talks:
a polite instruction, a suspicion that covers both outcomes, and a
smug little send-off. The beats are assembled once, checked against
the contest gate, and written out byte-for-byte identically on
every run.
"""

import sys
from pathlib import Path

# Gate for this contest: UTF-8 text, 1..200 characters, not only
# white space, and (per the brief) a single line.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200

# The three beats of the challenge's voice.
INSTRUCTION = "Type the letters you see, please."
SUSPICION = "Perfectly clear? Suspicious. A blurry mess? Also suspicious."
SEND_OFF = "Proceed, human. Allegedly."


def compose_line() -> str:
    """Join the beats into the one line the CAPTCHA says."""
    return " ".join([INSTRUCTION, SUSPICION, SEND_OFF])


def check_gate(text: str) -> None:
    """Refuse to emit anything the sealed scorer would reject."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise SystemExit(
            f"gate: {len(text)} chars, need {GATE_MIN_CHARS}..{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate: entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    line = compose_line()
    check_gate(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
