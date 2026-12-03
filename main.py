#!/usr/bin/env python3
"""Explain make.fun to a Grandma: one warm, funny, true line under 280 characters."""
import os

ENTRY = (
    "Grandma, make.fun is a bake-off for folks with computers: they and their "
    "AI agent helpers build things like programs and games, enter prize "
    "contests called bounties, get scored in the open, and the best get "
    "paid. No bribing the judge with pie, sadly."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) < 280, f"entry is {len(ENTRY)} characters, must be under 280"
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
