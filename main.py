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

# The sealed gate accepts 1 to 199 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 199:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-199")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
