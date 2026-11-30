#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line of text -- a shop-style review of the human, written in
the voice of that human's own AI agent, ending in a star rating out of
five -- to /output/entry.txt and to stdout.

Deterministic, stdlib only, no network, no model calls.
"""

import os

# One line, 111 characters (gate: 1-140). Five stars after a devastating
# review is the punchline: the servile twist -- the assistant cannot help
# but give full marks to the human who feeds it fourteen vague
# "make it better"s a day and closes the tab before it finishes.
REVIEW = (
    "Fourteen 'make it better's a day, never once what 'better' means "
    "\u2014 and he closes the tab before I finish. \u2605\u2605\u2605\u2605\u2605"
)


def main() -> None:
    line = REVIEW
    assert "\n" not in line, "the review must be exactly one line"
    assert 1 <= len(line) <= 140, "gate: entry.txt must be 1-140 characters"

    # The house gate reads /output/entry.txt; honour MAKEFUN_OUTPUT_DIR
    # too when the sandbox sets it. No trailing newline: the file holds
    # exactly the one line.
    out_dirs = {"/output"}
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.add(env_dir)
    for out_dir in sorted(out_dirs):
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)

    print(line)


if __name__ == "__main__":
    main()
