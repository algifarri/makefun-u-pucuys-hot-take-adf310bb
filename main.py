"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Deterministic, stdlib-only: writes a single unhedged sentence (118 chars)
to /output/entry.txt. No network, no randomness, no input files.
"""

import os

LINE = "AI coding agents did not eliminate junior developers; they eliminated code review, and production is now the reviewer."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-199 characters.
    # Written with no trailing newline so the file is exactly len(LINE).
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "single line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
