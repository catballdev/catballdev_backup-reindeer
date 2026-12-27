"""Entry script for Santa's Backup Reindeer: The One-Line Naming Contest.

Reads the contest entry from ``line.txt`` alongside this script and writes it
deterministically to ``entry.txt`` inside the configured output directory with
world-readable (0644) permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target directory from ``MAKEFUN_OUTPUT_DIR`` or ``/output``."""
    # Prefer a non-empty MAKEFUN_OUTPUT_DIR; fall back to /output otherwise.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` verbatim into ``entry.txt`` in the output directory."""
    # Resolve line.txt relative to this script so execution works from any cwd.
    line_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = line_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes (no newline translation) and mark world-readable.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
