#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Line You Say to Your Alarm Clock'.

Writes a single line (1-160 characters, UTF-8) to entry.txt in the
output directory given by MAKEFUN_OUTPUT_DIR (default /output).
The line is what you say to your alarm clock when it goes off and
you do not want to get up: a snooze negotiation, a promise of five
more minutes. The 7:09 in the line is one nine-minute snooze past a
7:00 alarm — the classic single snooze, bargained for with a chore
that has been put off since Tuesday.
"""

import os

LINE = "No no no, listen, if you let me sleep till 7:09 I'll fold the laundry that's been living on the chair since Tuesday, even the fitted sheet."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
