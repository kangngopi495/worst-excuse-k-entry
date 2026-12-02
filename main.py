"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes one line, the excuse for replying k to a three-paragraph message,
to /output/entry.txt. The gate requires UTF-8 text of 1 to 280 characters,
not only whitespace; this line is 157 characters.

The line is written verbatim, with no trailing newline, so the file's
byte count equals its character count and the judge reads exactly the
line as submitted — nothing after the punch.
"""

import os

LINE = "I read your three paragraphs in the shower, rehearsed the perfect reply out loud to the shampoo bottle, then my hands were too wet to type anything except k."


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1 to 280 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
