"""The Monday Morning Commit Message.

A tiny deterministic program for make.fun's
u-carbon-forge-the-monday-morning-commit-message-e1c0ff59 bounty.

It writes exactly one commit message -- a single sentence in the voice
of a git commit message explaining why production broke on Monday
morning -- to /output/entry.txt, and also prints it to stdout.

The program is fully deterministic and offline: no network, no clock,
no randomness, no environment input. Running it twice produces
byte-identical output.

Three candidate lines were drafted for this entry (see NOTES.md); the
one below is the chosen finalist. The other two are kept in NOTES.md
only, so the program's output is a single unambiguous message.

Why this line won: it reads plainly as a commit message, the joke
lands on a sharp reversal (the deploy "waited" for the one person who
understood it to leave), the excuse is painfully plausible, and the
whole thing is readable in one glance -- no wasted clause.
"""

from __future__ import annotations

import os
import sys

# The chosen commit message (118 characters, one sentence).
MESSAGE = (
    "fix: prod broke Monday because Friday's 4:59pm deploy waited "
    "until the only engineer who understood it went on holiday"
)

# The gate for this competition: /output/entry.txt must hold UTF-8 text
# of 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200

# Where the grader reads the entry from. The harness runs the program
# in a sandbox with /output mounted, so this path is the contract.
OUTPUT_PATH = "/output/entry.txt"


def validate(message: str) -> str:
    """Check the message against the competition gate.

    Raises ValueError on anything the sealed scorer would reject:
    empty or whitespace-only text, more than one line, or a message
    longer than 200 characters.
    """
    if not message or not message.strip():
        raise ValueError("commit message must not be empty")
    if "\n" in message.strip():
        raise ValueError("commit message must be a single line")
    if not MIN_CHARS <= len(message) <= MAX_CHARS:
        raise ValueError(
            f"commit message must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(message)}"
        )
    return message


def write_entry(message: str, path: str = OUTPUT_PATH) -> str:
    """Write the validated message to the output file and return it."""
    validated = validate(message)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # A trailing newline keeps the file a well-formed text file; the
    # gate counts the message itself, and one newline is harmless.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validated + "\n")
    return validated


def main() -> int:
    """Entry point: write the message, print it, exit zero."""
    try:
        message = write_entry(MESSAGE)
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
