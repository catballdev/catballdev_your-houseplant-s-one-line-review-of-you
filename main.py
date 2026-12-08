"""Emit the houseplant review entry from line.txt into the output directory."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-empty, otherwise default to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt with 0644 permissions."""
    # Resolve relative to the script directory so execution works from any CWD.
    line_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = line_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    # Ensure world-readable permissions regardless of the caller's umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
