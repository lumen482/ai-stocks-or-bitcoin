"""One line: whether AI stocks or Bitcoin outperforms over the next 12 months, and why.

Writes /output/entry.txt: 180 characters, taking a side rather than hedging.
"""
import os

LINE = (
    "Bitcoin: AI-stock valuations already price a decade of flawless growth, and when one "
    "earnings miss lands, the flight back to hard, boring, scarce BTC will be the trade of the year."
)


def entry_text() -> str:
    """The line as the judge reads it: one sentence, one side, under the limit."""
    return LINE


def main() -> None:
    dst = os.environ.get("OUTPUT_DIR", "/output")
    with open(os.path.join(dst, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
