import os

LINE = "I quit at 12%: your Roomba has bumped me 19 times and now thinks we're married."


def main():
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
