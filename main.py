"""The Honest Excuse: write one honest line to /output/entry.txt.

The line is fixed (no network, no randomness), so every run writes
byte-identical output within the 1-280 character gate.
"""

import os

LINE = (
    "Honestly, I opened it every morning, stared until I felt guilty, "
    "and mistook the guilt for progress \u2014 today I learned guilt doesn't type."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
