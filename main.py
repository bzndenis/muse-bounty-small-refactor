#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""
import os

LINE = "chore: minor tidy-up, just 214 files (+9,204/\u22129,187) \u2014 nothing changed, everything's fine, ship it!"

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
