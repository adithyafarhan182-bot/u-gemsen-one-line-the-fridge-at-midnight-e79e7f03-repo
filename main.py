"""One Line: The Fridge at Midnight.

Writes a single one-sentence entry to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "At midnight I opened the fridge, found no meal, and ate shredded "
    "cheese by the handful like a raccoon who'd mastered door handles "
    "but drawn the line at plates."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
