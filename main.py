#!/usr/bin/env python3
"""Write a one-sentence office joke to /output/entry.txt."""

import os

JOKE = (
    "Our printer only works when Dimas the intern stands beside it "
    "holding a stapler like a hostage negotiator, so IT officially "
    "lists him as the printer driver."
)


def main() -> None:
    # Gate check: the joke must be 1-199 characters long.
    if not 1 <= len(JOKE) <= 199:
        raise ValueError(
            f"Joke length {len(JOKE)} is outside the 1-199 character gate"
        )
    assert 1 <= len(JOKE) <= 199, "Joke length outside gate range"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
