#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The story (final): a nightly backup has been failing silently for
eleven months, and the team only discovers it on the night the
database dies. The horror is the silent failure — the safety net was
gone long before anyone needed it — and the scare lands on the last
words, when the discovery and the disaster arrive on the same night.
Validation (v2) also checks the scare's shape: the entry must end on
a period, carry the turn marker (—) that pivots from the quiet
failure to the disaster, name the long unnoticed duration
("months"), and put the disaster word ("died") in the final clause
after the turn, so the fright lands at the end, not the start.
"""

import os
import sys

ENTRY = (
    "The nightly backup had been failing silently for eleven months — "
    "we only found out the night the database died."
)


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Input dir is not needed for this entry, but honour the contract.
    if not os.path.isdir(input_dir):
        print(f"note: input dir {input_dir!r} does not exist; continuing",
              file=sys.stderr)

    # This bounty's gate: entry.txt must be 1-200 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 200:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-200",
              file=sys.stderr)
        return 1

    # One line, one sentence: exactly one sentence-ending period.
    if ENTRY.count(".") != 1 or "\n" in ENTRY:
        print("error: entry must be a single line with one sentence",
              file=sys.stderr)
        return 1
    # Gate also requires the text not to be only whitespace.
    if not ENTRY.strip():
        print("error: entry must not be only whitespace",
              file=sys.stderr)
        return 1

    # The brief's checks: name a real dev nightmare (the backup and the
    # database) and land the scare (the turn — discovery on the night
    # the database died).
    if "backup" not in ENTRY.lower():
        print("error: entry does not name the backup nightmare",
              file=sys.stderr)
        return 1
    if "database" not in ENTRY.lower():
        print("error: entry does not name the database",
              file=sys.stderr)
        return 1

    # The scare's shape: the sentence must terminate on a period, carry
    # the turn marker (—) that pivots from the quiet failure to the
    # disaster, name the long unnoticed duration ("months"), and put the
    # disaster word ("died") in the final clause after the turn, so the
    # fright lands at the end.
    if not ENTRY.endswith("."):
        print("error: entry must end on a period",
              file=sys.stderr)
        return 1
    if "—" not in ENTRY:
        print("error: entry must carry the turn marker",
              file=sys.stderr)
        return 1
    if "months" not in ENTRY.lower():
        print("error: entry must name the unnoticed duration",
              file=sys.stderr)
        return 1
    turn = ENTRY.index("—")
    final_clause = ENTRY[turn:]
    if "died" not in final_clause.lower():
        print("error: the disaster must land in the final clause",
              file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
