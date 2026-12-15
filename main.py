"""Entrypoint: write the exact entry line to /output/entry.txt.

The file is UTF-8 with no trailing newline; /output is created if needed.
"""

from pathlib import Path

LINE = "Sorry I'm late — a goose stared at me like I owed it money, so I walked the long way around the entire pond."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
