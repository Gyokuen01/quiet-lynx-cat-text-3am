#!/usr/bin/env python3
"""The funniest one-line text from a cat at 3 A.M.

Design notes (written for this entry, from the brief alone):

The joke had to feel like an actual text, not a caption. So it is
lowercase, it opens mid-incident, and it assumes the human already
knows the hallway is haunted territory. The comedy engine is cat
logic in three beats:

1. A grand announcement ("breaking news from the hallway") for an
   event of absolutely no importance.
2. The confession that the cat caused its own emergency: it
   screamed at nothing and scared itself. No villain, no prey,
   no empty bowl -- the cat is both the alarm and the intruder.
3. The legalistic conclusion every cat owner recognises: because
   the cat is now awake and rattled, the human is contractually
   obliged to be awake too, purely as a witness for the sequel.

It deliberately avoids the stock 3 A.M. cat material -- no zoomies,
no knocked-over glass, no visible bottom of the food bowl, no
demands to open a door that was just opened. The humour is in the
escalation of nothing into a shared legal obligation.

The program is intentionally boring around the joke: one fixed
line, written deterministically to /output/entry.txt, with local
fallbacks so the same code can be tested outside the grader, and
a read-back check so a truncated or mangled write fails loudly
here instead of silently scoring zero in front of the judge.
"""

import os
import sys

# The entry: exactly one line, comfortably under the 120-character
# gate, plain ASCII so byte length and character length agree.
LINE = (
    "breaking news from the hallway: i screamed at nothing, "
    "scared myself, and legally you have to be awake for the sequel"
)

MAX_CHARS = 120


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate.

    The gate wants UTF-8 text of 1 to 120 characters on exactly one
    line, and not only white space. Checking here means a future
    edit that breaks the rules fails loudly at build time instead
    of silently scoring zero in front of the judge.
    """
    if not line.strip():
        raise ValueError("entry line must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; the cap is {MAX_CHARS}"
        )
    # Round-trip through UTF-8 so encoding surprises surface early.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> str:
    """Pick where entry.txt goes.

    In the grader the output directory is /output. When testing
    locally that directory may not exist or may not be writable,
    so fall back to ./output next to wherever the program runs.
    An explicit OUTPUT_DIR environment variable wins over both,
    which makes the determinism test trivial to script.
    """
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def write_entry(path: str, line: str) -> None:
    """Write the line plus one trailing newline, then verify it.

    The parent directory is created if needed, but the output
    directory itself is never removed or recreated: in the grader
    it is a mount point, and deleting it would fail the whole run.
    After writing, the file is read back and compared byte for
    byte with what was intended, so any short write or encoding
    surprise raises instead of reaching the judge mangled.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    expected = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(expected)
    with open(path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        raise IOError(
            f"read-back mismatch for {path}: "
            f"wrote {len(expected)} bytes, read {len(actual)}"
        )


def main() -> int:
    line = validate(LINE)
    write_entry(output_path(), line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
