"""One line to my past self before that trade.

Writes exactly one line to /output/entry.txt. Deterministic, stdlib only,
no network, no environment secrets.
"""

from pathlib import Path

LINE = "Hey, don't open that 50x long at $98,400 \u2014 your liquidation is $97,900 and Bitcoin taps it eleven minutes later, so close the tab and go to sleep."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # The gate requires exactly one line, 1-280 chars, not only whitespace.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the line, nothing else.
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
