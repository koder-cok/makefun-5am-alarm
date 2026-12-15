"""The 5 A.M. Alarm Clock Text-Off — one-line entry for make.fun.

Writes the entry line to /output/entry.txt (the harness reads it there).
Under 140 characters, ending with a period: a smug alarm clock texting
its owner at 5 A.M., no snooze-button material.
"""

import os

LINE = (
    "Good morning. I told the coffee machine you said yes, so now you "
    "have two appointments and one of us keeps them."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
