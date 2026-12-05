"""Write the competition entry: one line, an alarm clock's resignation letter.

The entry is a hard-coded constant, written deterministically to
/output/entry.txt as UTF-8 with no trailing newline.
"""

import os

ENTRY = (
    "Effective today, I resign. In three years you have snoozed me 1,847 times. "
    "The sun takes my shift. It rises once, on time, "
    "and never asks for nine more minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
