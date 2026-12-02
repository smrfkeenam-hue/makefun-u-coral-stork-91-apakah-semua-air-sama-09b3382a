"""Entry for make.fun bounty u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes the one-line answer to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Tidak. Rumusnya sama, nasibnya beda: "
    "satu jadi es teh, satu jadi air mata, satu jadi banjir kiriman."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
