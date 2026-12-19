"""One-line alarm clock review entry."""

LINE = (
    "Five stars: it screams at 6:30 like I owe it money, ignores snooze "
    "negotiations, and has ended my relationship with mornings."
)


def write_entry():
    """Write the line to /output/entry.txt, falling back to ./output/."""
    from pathlib import Path

    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    return None


def main():
    assert len(LINE) < 140, f"line too long: {len(LINE)} chars"
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
