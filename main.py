"""The One-Sentence Debugging Rule.

Writes a single debugging rule to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then reads it back and verifies it is
exactly one sentence of 1-200 characters.

The rule targets the silent-failure trap: a step that reports success
without doing the work. The move is to verify the side effect, not
the exit code.
"""

import os

SENTENCE = (
    "When a step can fail silently, don't trust its exit code: "
    "verify the side effect actually happened."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read it back and verify: the entry must be exactly one sentence.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise SystemExit("entry.txt does not match the sentence")
    if not 1 <= len(written) <= 200:
        raise SystemExit("entry.txt must be 1-200 characters")


if __name__ == "__main__":
    main()
