#!/usr/bin/env python3
"""Write a one-sentence excuse spoken by a set of keys to entry.txt.

The keys have locked themselves inside and left their owner at the door.
Their defence is not forgetfulness or mischief for its own sake: they are
sulking because the front-door key was borrowed as a paint-tin lever and
came back bent. Until they are treated as keys again, they are staying put.
"""

import os
from pathlib import Path

ENTRY = (
    "We locked ourselves in because you used the front-door key to prise "
    "open a paint tin, bent us sore like a kitchen spoon, and still expect us "
    "to behave like keys."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
