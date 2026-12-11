"""Write the one-line late excuse entry for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "My alarm and I are in couples therapy—it keeps promising "
    "to wake me, then hits snooze on our relationship."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
