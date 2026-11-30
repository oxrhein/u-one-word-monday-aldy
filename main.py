"""One Word Monday entry.

The word for this Monday is "herewego": the week is already moving,
so there is no more waiting around — here we go.
"""

import os

WORD = "herewego"  # exactly 8 bytes, lowercase, no trailing newline


def output_dir() -> str:
    """Return the folder the entry file goes in.

    The grader sets MAKEFUN_OUTPUT_DIR; the rules name /output as the
    default. A plain "output" folder next to this script is the last
    resort so a local run still works.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return env_dir
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "/output"


def main() -> None:
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)


if __name__ == "__main__":
    main()
