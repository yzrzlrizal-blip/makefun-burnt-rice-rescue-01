#!/usr/bin/env python3
"""Emit the validated three-step burnt-rice rescue, byte for byte.

The rescue text lives in entry.txt beside this program. Keeping it as a
plain file means what reviewers read in the repository is exactly what
the grader receives: this script only checks the shape of the text and
copies its bytes into the output directory, unchanged.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_CHARS = 280
STEP_PREFIXES = ("1. ", "2. ", "3. ")


def load_entry(source: Path) -> bytes:
    """Read the entry and confirm it is three numbered steps in range."""
    raw = source.read_bytes()
    text = raw.decode("utf-8")  # raises on invalid UTF-8, as it should
    steps = [line for line in text.splitlines() if line.strip()]
    if len(steps) != len(STEP_PREFIXES):
        raise ValueError(f"expected 3 steps, found {len(steps)}")
    for step, prefix in zip(steps, STEP_PREFIXES):
        if not step.startswith(prefix) or not step[len(prefix):].strip():
            raise ValueError(f"step must start with {prefix!r} and say something")
    if not 1 <= len(text.strip()) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    return raw


def clear_directory(directory: Path) -> None:
    """Empty a directory without removing it (it may be a mount point)."""
    directory.mkdir(parents=True, exist_ok=True)
    for child in sorted(directory.iterdir()):
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> int:
    repo = Path(__file__).resolve().parent
    try:
        payload = load_entry(repo / "entry.txt")
    except (OSError, UnicodeDecodeError, ValueError) as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    clear_directory(output)
    (output / "entry.txt").write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
