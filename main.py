#!/usr/bin/env python3
"""Entry for make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9 (revision 3)."""
import os

ENTRY = "Grandma, I'm a prompt engineer: I rephrase orders until a robot does its homework properly, like you training Grandpa to load the dishwasher."
LIMIT = 200


def self_check(entry):
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= LIMIT, f"length {len(entry)} outside 1..{LIMIT}"
    words=entry.replace(":"," ").replace(","," ").split()
    assert len(words) <= 25, len(words)
    assert entry.count(".")==1 and entry.endswith(".")
    assert entry.startswith("Grandma,") and "prompt engineer" in entry and "robot" in entry
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    try:
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
