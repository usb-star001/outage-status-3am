"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one deterministic status line to /output/entry.txt.
"""

import os

LINE = (
    "03:05 \u2014 outage started at 3:01, on-call answered at 3:03, "
    "we're reading the logs, and this status page is our healthiest service."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
