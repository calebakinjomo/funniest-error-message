#!/usr/bin/env python3
"""Write the funniest error message for real life to /output/entry.txt.

The entry is one sentence, at most 25 words, an error message for an
everyday human problem with a realistic error code attached.
"""

import os

ENTRY = (
    "ERR_SESSION_EXPIRED: you opened the fridge, forgot why, "
    "and are now just standing here letting all the cold out."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
