"""One sentence that makes a stranger smile.

The line is a small wish dressed as a found surprise: the rest of the
day feeling like money discovered in a coat pocket not worn since last
winter. Warmth comes first — it is a wish for the stranger, not a joke
at their expense — and the wit is in the comparison, an ordinary
delight everyone recognises instantly. One sentence, no links, no
wallet addresses. Written to /output/entry.txt for the judge.

Revision: the validator now also refuses anything the judge's brief
forbids outright — a link or a wallet address smuggled into the line —
so a future edit to the sentence cannot silently break the gate's
"single sentence, no links or wallet addresses" rule.
"""

import re
from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 280

# A link or a wallet address would break the brief's rule 5, so refuse
# them here instead of trusting the sentence to stay clean.
FORBIDDEN = re.compile(r"https?://|www\.|\b0x[0-9a-fA-F]{4,}\b")


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-280 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if len(line) < 1:
        raise SystemExit("line is empty")
    if "\n" in line:
        raise SystemExit("line must be a single line")
    if FORBIDDEN.search(line):
        raise SystemExit("line must not contain a link or wallet address")
    if not line.rstrip().endswith((".", "!", "?")):
        raise SystemExit("line must end as one finished sentence")
    return line


# Beat 1: the wish — warmth aimed at the stranger's day.
WISH = "I hope the rest of your day feels like finding money in the pocket of a coat you haven't worn since last winter"
# Beat 2: the turn — naming why the surprise delights, which lands the wit.
TURN = "small, surprising, and entirely yours"


def build_line() -> str:
    return f"{WISH} — {TURN}."


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
