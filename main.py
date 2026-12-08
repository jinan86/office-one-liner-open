"""The Office One-Liner Open — entry generator.

Writes a single Office-style one-liner to /output/entry.txt.
Standard library only; no network access.
"""

import os

ENTRY = "The only thing that moves faster than a deadline around here is the rumor that the deadline moved."


def validate(text: str) -> bool:
    """Return True iff text is valid entry text: UTF-8, 1-280 chars, not blank."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 280):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def main() -> None:
    if not validate(ENTRY):
        raise ValueError("entry failed validation")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
