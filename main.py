"""One-line excuse from a grudge-bearing toaster (program/v1 harness)."""

import os

LINE = (
    "You shove my lever back down every morning for 'just thirty more "
    "seconds,' so today your brioche came up black: all thirty, plus "
    "nine years of interest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
