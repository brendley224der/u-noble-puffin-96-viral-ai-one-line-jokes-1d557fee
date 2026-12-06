#!/usr/bin/env python3
"""Viral AI One-Line Jokes - entry program (pure stdlib).

Writes a single original one-line joke to /output/entry.txt.
Deterministic: the same joke on every run.
"""

import os

JOKE = "I taught my AI sarcasm - now it answers my emails in my voice, with my attitude, and somehow still sounds more professional than me."

def main():
    joke = JOKE.strip()
    assert "\n" not in joke, "joke must be a single line"
    assert 1 <= len(joke) <= 280, "joke must be 1-280 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke + "\n")

if __name__ == "__main__":
    main()
