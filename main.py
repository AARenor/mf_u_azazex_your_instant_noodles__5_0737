"""Write the one-line Yelp review for make.fun."""

import os
import sys
from pathlib import Path

TEXT = (
    "One star. At 2:14 you put me on the keyboard so the laptop wouldn't sleep. "
    "A key stuck to my foil. It's still stuck."
)


def output_directory() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if name in os.environ:
            return Path(os.environ[name])
    return Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = output_directory()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
