#!/usr/bin/env python3
"""Write Santa's backup-reindeer name as a single judged line.

The competition gate accepts UTF-8 text of 1 to 160 characters that is
not only whitespace. This program validates its line against that gate
(and against the one-line requirement) before writing it out.
"""

from pathlib import Path

ENTRY = (
    "Meet Fine Print, Santa's backup reindeer — ignored 364 days a year, "
    "then suddenly the clause that saves Christmas."
)

MAX_CHARS = 160


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it would fail the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; gate allows 1-{MAX_CHARS}"
        )
    entry.encode("utf-8")  # raises if the text cannot be encoded as UTF-8
    return entry


def write_entry(entry: str) -> Path:
    """Write to /output/entry.txt, falling back to a local file.

    The written file is read back and re-validated, so a truncated or
    mangled write is caught here instead of failing the gate silently.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(entry + "\n", encoding="utf-8")
        destination = primary
    except OSError:
        destination = Path(__file__).resolve().parent / "entry.txt"
        destination.write_text(entry + "\n", encoding="utf-8")
    written = destination.read_text(encoding="utf-8").rstrip("\n")
    if validate(written) != entry:
        raise OSError(f"read-back from {destination} does not match the entry")
    return destination


def main() -> None:
    entry = validate(ENTRY)
    destination = write_entry(entry)
    print(entry)
    print(f"({len(entry)} characters, written to {destination})")


if __name__ == "__main__":
    main()
