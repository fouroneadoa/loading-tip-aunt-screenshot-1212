"""Loading screen tip for real life: the family group chat fights back.

One scene, one turn: you mute 214 unread messages, and by Sunday your
aunt is mailing you physical evidence with your silence circled.
"""

import os

TIP = (
    "Tip: Mute the family group chat at 214 unread messages; by Sunday "
    "your aunt is mailing you a printed screenshot with your silence circled."
)


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def check_gate(tip):
    # Bounty gate: one sentence, at most 25 words, 1-160 UTF-8 characters.
    assert "\n" not in tip, "entry must be a single line"
    assert len(tip.split()) <= 25, "entry exceeds 25 words"
    assert 1 <= len(tip) <= 160, "entry outside 1-160 characters"


def main():
    check_gate(TIP)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")


if __name__ == "__main__":
    main()
