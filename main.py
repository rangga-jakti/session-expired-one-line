"""One-line entry: the session-expired notice, honest edition.

The entry line is 151 characters long.
"""

import os
from pathlib import Path

LINE = (
    "Session terminated for your protection: 847 seconds without input "
    "suggested either a hijacker, or a person thinking, and we cannot "
    "risk the second one."
)


MAX_CHARS = 199


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1 to {MAX_CHARS} characters, got {len(line)}"
        )


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
