#!/usr/bin/env python3
"""Print a one-line alarm clock review and save it to the output file."""

LINE = (
    "Five stars for reliability, zero for compassion: this alarm treats "
    "6:00 a.m. like a court order and me like the defendant."
)


def write_entry() -> None:
    """Write the line to /output/entry.txt, falling back to ./output/."""
    from pathlib import Path

    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
