#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short, warm letter to a friend who sent crypto to the wrong network:
the stomach-drop of refreshing a transaction hash that will never bounce
back, and the one honest lesson worth keeping — always send a tiny test
amount first.
"""

import os
import sys

LETTER = (
    "Hey,\n\n"
    "I know that stomach-drop. You sent it to the wrong network, then kept "
    "refreshing the transaction hash like it might bounce back the way a "
    "wrong email does. It won't. The silence after is the worst part — "
    "not the money, just knowing it was your own tap, not the market.\n\n"
    "Here's the one thing worth keeping: send a tiny test amount first, "
    "and check the first and last characters of the address before the "
    "real send. Thirty seconds, and the big send gets boring. "
    "Boring is good.\n\n"
    "Almost everyone makes this mistake once. Almost nobody makes it "
    "twice. You're not a careless person — you just found where the cliff "
    "edge is. Keep going, smaller and slower. I'm right here.\n\n"
    "— me"
)


def validate(text):
    if not 1 <= len(text) <= 700:
        raise ValueError(f"letter must be 1-700 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("letter must not be whitespace-only")
    if text != text.strip():
        raise ValueError("letter must not have leading/trailing whitespace")
    return text


def main(argv):
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    validate(LETTER)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    data = LETTER.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("read-back verification failed: bytes differ")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
