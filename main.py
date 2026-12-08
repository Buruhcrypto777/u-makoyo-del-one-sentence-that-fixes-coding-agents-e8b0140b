"""Entry for the make.fun bounty "One Sentence That Fixes Coding Agents".

Writes a single system-prompt line to entry.txt in the output directory
(OUTPUT_DIR if set, otherwise /output). Pure Python standard library,
deterministic: the same bytes on every run.
"""

import os

# The line is assembled from named fragments so each clause stays readable
# and editable on its own; joining with "" keeps the spacing exact.
_FRAGMENTS = (
    "Before you say done, run the real build and test commands yourself ",
    "and paste their actual output in your reply; ",
    "a claim with no command output is not finished work.",
)


def build_line():
    return "".join(_FRAGMENTS)


def resolve_output_dir():
    return os.environ.get("OUTPUT_DIR") or "/output"


def main():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
