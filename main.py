"""Write the one-line status update entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Day three: Supervisor-2, the agent I built to watch me do the "
    "five-minute task, just requested a five-minute break."
)
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def output_dir() -> Path:
    """Return the grader-provided output directory, or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the file exactly one line with no trailing newline.
    (target_dir / OUTPUT_NAME).write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
