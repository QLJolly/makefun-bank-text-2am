"""Write the 2 A.M. bank-text one-liner to /output/entry.txt.

Candidates considered:
- A haunted ventriloquist dummy prompting the account to open a second
  account under a fake name.
- A metal detector bought to find finances the owner had just buried.
- A fog machine giving a studio apartment weather instead of rent money.
The fog machine won: the purchase, balance, and payoff all land at once.
"""

from pathlib import Path

LINE = (
    "It's your checking account: $318 for a fog machine at 2:04 AM. "
    "Balance $4.52. Our studio now has weather, just no rent money."
)
OUTPUT = Path("/output/entry.txt")


def main(output: Path = OUTPUT) -> None:
    assert 1 <= len(LINE) <= 179, len(LINE)
    assert "\n" not in LINE
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
