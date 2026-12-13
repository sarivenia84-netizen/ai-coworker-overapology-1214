"""Print and save the one-line AI coworker comedy entry."""

from pathlib import Path

ENTRY_LINE = "Our AI coworker rewrote my 200-line function into 12 lines, then spent 400 lines of comments apologizing for it."
OUTPUT_FILE = Path("/output/entry.txt")


def save_entry() -> None:
    """Save the entry, creating its output directory if needed."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(f"{ENTRY_LINE}\n", encoding="utf-8")


def main() -> None:
    """Save and print the entry."""
    save_entry()
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
