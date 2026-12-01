#!/usr/bin/env python3
"""Last Words at 1 Percent — writes one original one-liner to /output/entry.txt.

Deterministic: the same line every run. No network, no input, no secrets.
The line is the phone's own last words as its battery hits 1%: it leans on
the true detail that a phone can linger at 1% far longer than 1% should
last, and spends that borrowed time on one last petty pleasure.
"""
import os

LINE = (
    "I held 1% for an hour just to watch you text your ex. "
    "Worth it. Goodbye."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
