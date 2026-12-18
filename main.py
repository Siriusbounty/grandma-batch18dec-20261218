"""Grandma one-liner entry: glasses lost, cake found, inheritance revised."""

import os

ENTRY = "I put my glasses on to find my glasses, found cake instead, so your inheritance is now crumbs. Love, Grandma."
CAP = 120


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
