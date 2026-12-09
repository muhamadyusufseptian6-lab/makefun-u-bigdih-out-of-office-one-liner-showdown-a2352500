"""Out-of-Office One-Liner Showdown (make.fun).

Writes one short out-of-office auto-reply line to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, stdlib only.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm out of the office until Monday, feeding ducks and letting "
    "emails nap in that order \u2014 urgent? The ducks have spoken."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
