#!/usr/bin/env python3
"""Write a reusable product-photo prompt formula plus one filled example to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = (
    "Formula: 'Studio product photo of [product: material + color + one hero detail], "
    "centered on [background: seamless color/surface], [lighting: source, direction, shadow], "
    "shot at [angle: 45 degrees / eye-level / top-down], [lens: 85mm, f/8, sharp front-to-back], "
    "[style: clean e-commerce, true color, no props, text or watermark], square crop, generous margin.' "
    "Example: 'Studio product photo of a matte sage ceramic mug with speckled glaze, centered on a seamless "
    "warm-white backdrop, soft window light from upper left casting a gentle shadow, shot at 45 degrees, "
    "85mm f/8 sharp front-to-back, clean e-commerce style, true color, no props, text or watermark, "
    "square crop, generous margin.'"
)
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 119
MIN_WORDS = 40


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    words = len(text.split())
    if words < MIN_WORDS:
        raise ValueError(f"entry must be at least {MIN_WORDS} words, got {words}")
    if words >= 120 or words > MAX_WORDS:
        raise ValueError(f"entry must be under 120 words, got {words}")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a reusable product-photo prompt formula plus one filled example."
    )
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args(argv)
    try:
        text = validate_entry(ENTRY)
        write_entry(args.output, text)
    except Exception as exc:
        print(f"error: failed to write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    words = len(text.split())
    print(
        f"wrote {words}/{MAX_WORDS} words ({120 - words} under the 120-word limit), "
        f"{len(text)} characters ({len(text.encode('utf-8'))} bytes), "
        f"1 line, to {args.output}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
