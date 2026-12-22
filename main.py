#!/usr/bin/env python3
"""Validate and emit the one-line pajamas excuse entry.

Stdlib only. Reads entry.txt beside this script, validates exactly
one sentence of at most 120 characters with no hashtag, emoji or
link, writes it best-effort to $MAKEFUN_OUTPUT_DIR/entry.txt and
/output/entry.txt, prints the entry, and exits 0.
"""
import os
import re
import sys

ENTRY = (
    "These aren't pajamas, they're my official uniform for an "
    "emergency meeting with the bed scheduled last night."
)


def load_entry() -> str:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ENTRY


def validate(text: str) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "#" in text:
        raise ValueError("entry must not contain a hashtag")
    if re.search(r"https?://|www\.", text):
        raise ValueError("entry must not contain a link")
    if any(ord(ch) > 0x2500 for ch in text):
        raise ValueError("entry must not contain emoji")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    return text


def try_write(target: str, text: str) -> bool:
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        with open(target, encoding="utf-8") as fh:
            return fh.read().strip() == text
    except OSError:
        return False


def main() -> int:
    text = validate(load_entry())
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    for target in dict.fromkeys(targets):
        try_write(target, text)  # best-effort; never blocks the entry
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
