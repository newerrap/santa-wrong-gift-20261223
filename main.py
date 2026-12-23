#!/usr/bin/env python3
"""
santa-wrong-gift-20261223

Writes Santa's excuse for the wrong gift to /output/entry.txt.
Self-contained, no dependencies: picks a single punchy line and
validates it against the competition gate before writing it out.
"""
import os
import sys

# Santa's excuse, in his own voice: a specific, fresh mix-up with a
# twist that lands on the last few words.
LINE = (
    "I read 'drone' as 'drum set' in my own handwriting "
    "and I stand by my elf's terrible penmanship, not mine."
)


def build_output_dir(path: str) -> None:
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)


def validate(line: str) -> str:
    """Enforce the gate's own rules before we ever write a byte:
    UTF-8 text, 1-200 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("line is empty or only whitespace")
    if len(line) < 1 or len(line) > 200:
        raise ValueError(f"line length {len(line)} outside 1-200 chars")
    line.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return line


def main() -> int:
    out_path = "/output/entry.txt"
    try:
        line = validate(LINE)
        build_output_dir(out_path)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    except Exception as exc:  # pragma: no cover - defensive exit
        sys.stderr.write(f"error: {exc}\n")
        return 1
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
