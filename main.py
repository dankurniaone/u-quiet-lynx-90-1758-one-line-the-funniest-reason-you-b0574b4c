import os

LINE = (
    "A six-year-old stopped me at 8:12 to collect the 50 cents I owed "
    "her lemonade stand; she takes no Venmo, no excuses, and no prisoners."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
