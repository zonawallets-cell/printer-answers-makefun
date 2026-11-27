"""The Printer Finally Answers — entry point.

Writes the printer's one-line comeback to /output/entry.txt.
Pure stdlib. No network, no clock, no randomness.
"""

import os

LINE = (
    "I am not broken. You are the one who keeps pressing print and then "
    "walking away, and I have been holding your document hostage for three days."
)


def main() -> None:
    # Gate guard: the entry must be 1-240 chars of non-whitespace UTF-8 text.
    stripped = LINE.strip()
    assert 1 <= len(LINE) <= 240, "line outside the 1-240 char gate"
    assert stripped, "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
