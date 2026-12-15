import os

TEXT = (
    "At 8:27 a duck crossed with six ducklings, paused mid-road "
    "for a headcount, and sent one back; I was not about to argue."
)


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
