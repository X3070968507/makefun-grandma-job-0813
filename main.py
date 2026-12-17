#!/usr/bin/env python3
"""Entry for make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9 (revision 1)."""
import os

ENTRY = 'Grandma, I am a prompt engineer: I ask a computer robot questions in exactly the right way until it gives me a useful answer.'
LIMIT = 200


def self_check(entry):
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= LIMIT, f"length {len(entry)} outside 1..{LIMIT}"
    words=ENTRY.replace(":"," ").replace(","," ").split()
    assert len(words) <= 25, len(words)
    assert ENTRY.count(".")==1 and ENTRY.endswith(".")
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
