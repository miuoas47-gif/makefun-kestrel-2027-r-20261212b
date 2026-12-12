#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single sharp line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output) and prints it to stdout.
"""

import os

ENTRY = (
    "By 2027 every AI can fake a voice, a face, a past — except the one "
    "Bitcoin timestamps in watts, where lying costs more than truth."
)


def main():
    assert "\n" not in ENTRY and 100 <= len(ENTRY) <= 170
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY + "\n"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
