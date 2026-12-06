"""Bitcoin Price Tomorrow: One Number, One Reason.

Call made 6 Dec 2026 with BTC near $43,000 after the early-December
capitulation (about $59,600 on 1 Dec, a $42,000 low on 4 Dec).
"""

import os

LINE = (
    "$44,200 — the capitulation low has held twice and short covering "
    "into thin Sunday liquidity should carry the bounce toward last "
    "week's breakdown shelf."
)


def check(line: str) -> str:
    assert 1 <= len(line) <= 280, len(line)
    assert line.count("$") == 1, "exactly one price"
    return line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
