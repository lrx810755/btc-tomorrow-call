"""BTC Tomorrow: The Sharpest One-Line Call entry for make.fun."""

import os

# The entry line: 126 characters, limit 160.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "BTC closes tomorrow at $51,200 as a cooler-than-expected US CPI print revives risk appetite and squeezes shorts above $50,000."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
