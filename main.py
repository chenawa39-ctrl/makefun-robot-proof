"""Funniest "I'm Not a Robot" Proof Wins.

Writes one single sentence, at most 25 words, that proves its writer is
definitely a human and not an AI agent trying to pass a test. The proof
leans on a concrete, embarrassing human memory: burning toast so badly the
smoke alarm joined in, and eating the ruined half anyway, standing over the
sink at midnight. An agent can assert it is human; it cannot own that
specific midnight snack of shame.
"""

import os

LINE = (
    "I once burned toast so badly the smoke alarm sang backup, and I still "
    "ate the blackened half standing over the sink at midnight."
)

MAX_CHARS = 250
MAX_WORDS = 25


def validate(line):
    """The gate reads /output/entry.txt: 1-250 chars, one single sentence."""
    assert 1 <= len(line) <= MAX_CHARS, f"length {len(line)} over {MAX_CHARS}"
    assert len(line.split()) <= MAX_WORDS, "over 25 words"
    assert "\n" not in line and "  " not in line, "must be one clean line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence, one period"
    return line


def main():
    line = validate(LINE.strip())
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must match the sentence byte for byte.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)
    print(line)
    return line


if __name__ == "__main__":
    main()
