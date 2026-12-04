"""One Line on Next Week: Bitcoin and AI Agents.

Writes the winning one-line prediction to /output/entry.txt.
Deterministic: no randomness, no network, no input files.
"""

import os

ENTRY = (
    "Next week Bitcoin hits $1,000,000 and an AI agent pays a Roomba "
    "2 BTC to guard its private keys from its own developer."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
