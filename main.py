#!/usr/bin/env python3
"""Write the one line said to an alarm clock to /output/entry.txt."""

import os

LINE = (
    "Shh, nine more minutes — I'll skip the shower, dress in the car, "
    "and tell work the bridge was closed again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
