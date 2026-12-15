"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "I left at 8:03, but my elevator stopped at all 11 floors "
    "collecting signatures on its petition to retire as stairs."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
