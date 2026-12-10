"""AI runs late entry: an assistant's excuse for being late to work.

The program writes one line to /output/entry.txt. The line is the entry
for make.fun's "One Line, One Excuse: The AI Runs Late" bounty: the
funniest excuse an AI assistant can offer for being late, judged on
laughs, voice and freshness.

The excuse itself: the assistant spent the morning weighing 12,100
tokens of possible excuses before picking this one, and the Wi-Fi
blamed the traffic. An overthinking AI apologising with the very
machinery that made it late.
"""

import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Sorry I'm late — I spent the morning weighing 12,100 tokens of "
    "excuses before picking this one, and the Wi-Fi blamed the traffic."
)


def validate(text: str) -> str:
    """Return the entry text, raising ValueError when it breaks the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, max is {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("entry must be one line, no line breaks")
    return stripped


def write_entry(text: str) -> Path:
    """Write the validated entry to /output/entry.txt and report it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    return OUTPUT_PATH


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
