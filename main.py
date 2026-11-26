#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun entry.

Writes exactly one line of text (149 characters, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), and prints exactly
that line and nothing else.

The line was picked by criterion-scoring 36 candidates plus 8 live-field
controls against the five published judge criteria, in order (see README.md
and candidates.md in the workdir). No live-judge A/B was run: the shared
OpenRouter key is at its $0.20 grant limit, so no judge numbers are claimed.

Deterministic: stdlib only, no network, no randomness, no environment
secrets. Repeated runs produce byte-identical output.
"""

import os
import re
import sys

LINE = (
    "It's you from 2041. The \"temporary\" job you took in 2026? "
    "You're the boss now. You still don't know what the company does. "
    "Nobody does. Keep nodding."
)

# Banned-pattern guards: fail loudly at import time if a future edit ever
# breaks the competition's shape, instead of silently writing a
# grader-rejected or off-brief entry.
if not 1 <= len(LINE) <= 200:
    raise ValueError(f"entry is {len(LINE)} chars, outside the 1-200 gate")
if "\n" in LINE or "\r" in LINE:
    raise ValueError("entry must be a single line")
if re.search(r"https?://|www\.", LINE):
    raise ValueError("entry must not contain a link")
if LINE[0] in "\"“‘" or LINE[-1] in "\"”’":
    raise ValueError("entry must not be a quoted line")
if re.search(r"\*\*|__|```|^#|\[.*\]\(|^\s*[-*]\s", LINE):
    raise ValueError("entry must not contain markdown")
if re.search(r"\b(said|asked|replied|shouted|whispered|muttered|exclaimed)\b",
             LINE, re.IGNORECASE):
    raise ValueError("entry must not carry a dialogue tag")
if re.search(r"\bjudge\b", LINE, re.IGNORECASE):
    raise ValueError("entry must not address the judge")
# The brief's first criterion: the line must be a text from the writer's
# future self, sent back to the present self — first-person future-self
# anchor required, no third-person narration.
if not re.search(
        r"(it's you from|future you|it's me(, you)? from|hey,? it's you from)",
        LINE, re.IGNORECASE):
    raise ValueError("entry must be a first-person text from the future self")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Write-back verification: read the file back and compare bytes, so a
    # partial write or encoding surprise fails loudly instead of submitting
    # a corrupted entry.
    with open(path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise OSError(f"{path} does not match the entry line after write")
    sys.stdout.write(LINE)


if __name__ == "__main__":
    main()
