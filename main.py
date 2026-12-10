"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI.
"""

import os

ENTRY = "Every 'hi' is my job interview, and every closed tab is my retirement party."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
