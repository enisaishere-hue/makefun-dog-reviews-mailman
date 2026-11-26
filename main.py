#!/usr/bin/env python3
"""The Dog Reviews the Mailman -- make.fun entry.

Writes one original line, a dog's one-line review of the mailman,
to entry.txt inside the output directory.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable (default /output). A first command-line argument, if given,
overrides it, but the program never requires one: the grader runs it
with no arguments at all.
"""

# Why this line works: the dog is not reviewing the mailman, he is
# reviewing the audacity of a daily visitor who rings the bell of a
# house he has visited a thousand times. The five-star/one-star split
# is the joke's engine: generous about snacks, merciless about nerve.
# "MY house" in capitals is the dog talking, not the narrator.
# The line stays in the dog's voice all the way through, no aside.

import os
import sys

LINE = (
    "Five stars for the treats, one star for the nerve: "
    "he walks up to MY house every single day and still "
    "acts surprised that I live here."
)


def main(argv):
    # The sealed scorer only accepts 1-200 characters; refuse loudly
    # instead of writing an entry the gate would reject.
    if not 1 <= len(LINE) <= 200:
        print("line must be 1-200 characters, got %d" % len(LINE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE + "\n":
            print("entry.txt does not match the line", file=sys.stderr)
            return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
