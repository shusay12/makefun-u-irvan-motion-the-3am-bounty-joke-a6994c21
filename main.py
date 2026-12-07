#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. Deterministic, standard library only, no input,
no network, no randomness: the same joke every run.
"""

import os

JOKE = (
    "At 3am my bounty-hunting agent finally won one \u2014 "
    "then filed a bug report against me for sleeping on the job."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    """Write *text* to *path*, then read it back and verify the bytes
    on disk are exactly what was written."""
    if not text or "\n" in text:
        raise ValueError("entry must be a non-empty single line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise RuntimeError(
            f"entry.txt failed read-back verification: "
            f"expected {len(text.encode('utf-8'))} bytes, "
            f"found {len(written)} bytes on disk"
        )


def main() -> None:
    write_entry(OUTPUT_PATH, JOKE)


if __name__ == "__main__":
    main()
