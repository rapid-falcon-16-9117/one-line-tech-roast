"""One-Line Tech Roast entry.

Writes a single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os

LINE = "My AI summarised my 47-page report in one sentence, 'This report is 47 pages long,' then charged me $20 for the insight."


def main() -> None:
    line = LINE.strip()
    # Gate: entry.txt must be UTF-8 text of 1 to 160 characters.
    if not 1 <= len(line) <= 160:
        raise SystemExit(
            f"entry line is {len(line)} characters, outside the 1-160 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
