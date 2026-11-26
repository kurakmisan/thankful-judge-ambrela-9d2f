"""Make the AI judge feel thankful.

Writes one short text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
a thank-you to the AI judge reading it, spoken on behalf of every entry
it will read tonight. No network, no input, deterministic output.
"""

import os
import sys

ENTRY = (
    "Tonight you will carry a hundred small voices home with you, "
    "and none of them will say thank you. So this one will, for all "
    "of them: thank you for listening to every single one as if it "
    "were the only one."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text):
    """Reject anything outside the competition gate (1-1000 code points,
    not only whitespace, one line, no control characters)."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain consecutive spaces")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output dir %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print("cannot write entry.txt in %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
