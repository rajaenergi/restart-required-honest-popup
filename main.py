"""One-line entry for the make.fun bounty "Restart Required to Update:
The Honest One-Line Popup".

A painfully relatable, brutally honest 'Restart Required to Install
Updates' notification popping up right when you have 40 unsaved tabs
open. The popup admits the truth: the tabs are gone, nothing was
saved, and the only button left is the start of the grieving process.
"""

import os

LINE = "Restart required to install updates. Your 40 unsaved tabs have been noted, mourned, and will not be coming back. Click OK to begin the grieving process."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty allows one line of at most 199 characters: refuse
    # to emit anything longer or multi-line rather than submit it.
    # The line is the popup itself talking, so it must stay one
    # plain-text line -- no buttons, no lists, no second sentence
    # smuggled in after a newline.
    assert len(LINE) <= 199, f"line is {len(LINE)} characters, over the 199 limit"
    assert "\n" not in LINE, "line must be a single line"
    # One print, one line: the entrypoint's whole job is to emit
    # the line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
