#!/usr/bin/env python3
"""Write the winning fridge text to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "hey. you said 'just water' 20 minutes ago, then stood in my light "
    "eating shredded cheese by the handful like a raccoon with a mortgage. "
    "go to bed"
)


def output_candidates() -> list[Path]:
    """Preferred output dirs, in order: env var, /output, local output/."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return [Path(env)]
    candidates = []
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        candidates.append(Path("/output"))
    candidates.append(Path("output"))
    return candidates


def validate(entry: str) -> None:
    """Enforce the gate: UTF-8 text, 1-160 characters, exactly one line."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    last_error: OSError | None = None
    for out in output_candidates():
        try:
            out.mkdir(parents=True, exist_ok=True)
            path = out / "entry.txt"
            path.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError as exc:  # e.g. /output exists but is not writable
            last_error = exc
            continue
        # Round-trip: what landed on disk must be the entry, one line.
        on_disk = path.read_text(encoding="utf-8")
        if on_disk != ENTRY + "\n":
            raise RuntimeError(f"round-trip mismatch in {path}: {on_disk!r}")
        validate(on_disk.rstrip("\n"))
        print(f"wrote {path} ({len(ENTRY)} chars, round-trip OK)")
        return
    raise RuntimeError(f"no writable output directory: {last_error}")


if __name__ == "__main__":
    main()
