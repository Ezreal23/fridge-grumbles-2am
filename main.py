#!/usr/bin/env python3
"""Print the fridge's 2 a.m. complaint."""

from pathlib import Path

LINE = (
    "At 2 a.m. I hum to stay cold while the cat, asleep on my warm top, "
    "gets praised for purring."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
