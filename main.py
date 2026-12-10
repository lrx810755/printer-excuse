"""The Printer Excuse Open entry for make.fun."""

import os

# The entry line: 119 characters, limit 160.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "The printer isn't jammed, it's staging a protest — it refuses to print anything until someone finally reads the manual."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
