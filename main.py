"""Mom Just Learned to Text — one-liner entry.

The joke is a wrong-recipient accident in three beats: a private confession
meant for one kid, the dawning horror that the other kid is reading it in the
family group chat, and mom's breezy cover-up greeting. The em dash sign-off
is the formal signature a new texter adds because she still thinks a text is
a letter.
"""

import os

LINE = (
    "I meant to text your sister privately: you're still my favorite. "
    "Wait, why is she in this chat? Hi everyone!! — Mom"
)


def main() -> None:
    text = " ".join(LINE.split())  # guarantee exactly one line
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except PermissionError:  # local dev fallback; the judge provides /output
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
