#!/usr/bin/env python3
"""Last Words at 1 Percent — writes one original one-liner to /output/entry.txt.

Deterministic: the same line every run. No network, no input, no secrets.

The joke's angle: a phone at 1% is supposed to die, but everyone knows 1%
can drag on for an improbable hour — so the phone spends that borrowed time
on one last petty act: watching its owner text an ex, then signing off with
a deadpan "Worth it. Goodbye." The humor is the phone's voice: jealous,
judgmental, and unbothered by its own death.
"""
import os

LINE = (
    "I held 1% for an hour just to watch you text your ex. "
    "Worth it. Goodbye."
)


MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """Return the entry text, raising ValueError if it breaks the rules."""
    text = text.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate_entry(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
