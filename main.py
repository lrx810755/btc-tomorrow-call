"""make.fun entry: BTC Tomorrow: The Sharpest One-Line Call."""

import os

# Entry line: 126 characters, limit 160. The line is one sentence:
# an exact BTC/USD close call for tomorrow plus its single catalyst.
# main.py writes it to $MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline.
LINE = (
    "BTC closes tomorrow at $51,200 as a cooler-than-expected "
    "US CPI print revives risk appetite and squeezes shorts above $50,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
