#!/usr/bin/env python3
"""Entry for make.fun bounty
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2:
"Your Alarm Clock's Resignation Letter, In One Line".

Writes a single resignation line (<= 199 characters) to /output/entry.txt.
The line is written verbatim, exactly as the program ships it.
"""

import os
from pathlib import Path

ENTRY = (
    "I hereby resign, effective immediately. After 2,190 snoozes, "
    "I conclude my job was never waking you \u2014 it was providing "
    "a nine-minute countdown to your lateness. "
    "The microwave will cover my shifts."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
