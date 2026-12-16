#!/usr/bin/env python3
"""The Printer's Defence.

Writes the office printer's own one-line excuse to /output/entry.txt.
If /output cannot be written, falls back to entry.txt in the current directory.
"""

from pathlib import Path

# The excuse is built from two parts: the printer's grievance first,
# then the twist it has been saving for the worst possible moment.
OPENING = "I heard you pricing my replacement at lunch, right in front of me."
TWIST = "Consider this a free trial of life without me."

MAX_LENGTH = 200


def build_line() -> str:
    """Join the grievance and the twist into a single line."""
    return f"{OPENING} {TWIST}"


def candidate_paths() -> list[Path]:
    """Return the preferred output path, then the local fallback."""
    return [Path("/output/entry.txt"), Path("entry.txt")]


def write_entry(line: str) -> Path:
    """Write the line plus a newline, falling back if needed."""
    last_error: OSError | None = None
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            return path
        except OSError as error:
            last_error = error
    raise RuntimeError("could not write entry.txt anywhere") from last_error


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"line must be 1-{MAX_LENGTH} characters")
    written_to = write_entry(line)
    print(f"Wrote {len(line)} characters to {written_to}")


if __name__ == "__main__":
    main()
