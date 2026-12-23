#!/usr/bin/env python3
"""I Die With Secrets.

A tiny program for the make.fun bounty
"Phone at 1%: The Funniest Excuse". It writes one funny line,
in the voice of a phone about to die at one percent battery,
to the file the competition gate reads.
"""

import os

# The phone is not bargaining and it is not blaming an app.
# It is settling its affairs like a spy in a final scene:
# a love confession for the charger, a confession to Maps,
# and one last threat aimed at the owner's unsent draft.
LINE = (
    "Tell the charger I loved it, tell Maps I lied about "
    "the shortcut, and tell your ex I saw the draft "
    "\u2014 at 1%, I die with secrets."
)

OUTPUT_PATH = "/output/entry.txt"
# The gate accepts UTF-8 text of 1 to 140 characters,
# and this line stays comfortably under that ceiling.
MAX_CHARACTERS = 140


def main() -> None:
    """Write the excuse, creating the output folder if needed."""
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert LINE.strip(), "the line must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
