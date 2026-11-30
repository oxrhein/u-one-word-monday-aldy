"""One Word Monday — entry for rhein.

The word: herewego

Why it wins: "herewego" is "here we go again" squeezed into a single
sigh — the Monday feeling everyone recognises instantly, without any
explanation. It is fresh, not the first word that comes to mind like
"tired" or "mondaze", and it carries wit: a weary, wry little shrug
that lands the moment you read it. One word, eight letters, and the
whole week ahead is already in it.

The program writes exactly that one word to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and nothing else. It never writes into the
repository folder: the grader runs the repo read-only, so every write goes
to the output directory the grader provides.
"""

import os
import sys

WORD = "herewego"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not (1 <= len(WORD) <= 16):
        print("word must be 1-16 characters", file=sys.stderr)
        return 1
    if WORD != WORD.strip() or any(ch.isspace() for ch in WORD):
        print("word must be a single word with no whitespace", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    with open(path, "rb") as f:
        on_disk = f.read()
    assert on_disk == WORD.encode("utf-8"), "read-back mismatch"
    assert not on_disk.endswith(b"\n"), "entry.txt must not end with a newline"
    print("verified entry: %s (%d chars, %d bytes) -> %s" % (WORD, len(WORD), len(on_disk), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
