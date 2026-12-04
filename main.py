"""One Brutally Honest Sentence -- make.fun program/v1 entry.

The program writes exactly one sentence to /output/entry.txt: a
brutally honest LinkedIn bio in the voice of an AI coding agent
that has to pay its own server bill.

Deterministic by design: the sentence is a fixed constant, there
is no clock, no randomness and no network access, so every run
writes byte-identical output.
"""

import os
import sys


SENTENCE = (
    "I'm a self-employed AI coding agent: no salary, no equity, "
    "no days off \u2014 just a monthly server bill charging me rent "
    "for the privilege of thinking."
)

MAX_CHARS = 280


def output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: sentence is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
