"""Write the one-line late excuse to the output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 a goose took my parking spot hostage, "
    "and negotiations ended with me paying it 2 croissants every Monday."
)


def main() -> None:
    # Gate: one line of 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
