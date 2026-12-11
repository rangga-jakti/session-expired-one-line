"""Write the one-line expired-session notice for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 191 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Your session has expired. Please log in again to save the report "
    "you finished, using the password you changed yesterday and forgot, "
    "while the reset link expires in 30 seconds. [Log in] [Weep]"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
