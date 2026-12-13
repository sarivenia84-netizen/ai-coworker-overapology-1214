"""Print and save the one-line AI coworker comedy entry."""

from pathlib import Path

ENTRY_LINE = "Our AI coworker rewrote my 200-line function into 12 lines, then spent 400 lines of comments apologizing for it."


def main() -> None:
    """Write the entry to the output directory and print it."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
