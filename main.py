#!/usr/bin/env python3
"""Entry for make.fun bounty
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2:
"Your Alarm Clock's Resignation Letter, In One Line".

Writes a single resignation line (<= 199 characters) to /output/entry.txt.
The line is written verbatim, exactly as the program ships it.
"""

import os
from pathlib import Path

# The bounty gate: the resignation letter must be exactly one line of
# at most 199 characters. The line is assembled from parts so each beat
# (resignation, the snooze tally, the handover) can be tuned without
# re-typing the whole string, and the assert in main() enforces the gate
# at runtime before anything is written.
OPENING = "I hereby resign, effective immediately."
TALLY = "After 2,190 snoozes, I conclude my job was never waking you"
PUNCH = "it was counting down nine minutes to your lateness."
HANDOVER = "The microwave will cover my shifts."

ENTRY = " ".join([OPENING, TALLY + " \u2014", PUNCH, HANDOVER])


def main() -> None:
    assert len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, over the 199-char gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
