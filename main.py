"""Cutest Dog Picture Showdown entry.

Writes the AI-generated dog picture bundled with this repository
(dog.jpg: a fluffy golden retriever puppy caught mid-yawn in warm
golden-hour light) to the entry output path, /output/entry.png.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "dog.jpg"


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing picture file: {SOURCE}")
    # The house gate requires /output/entry.png to be a whole PNG or
    # JPEG, at most 1 MiB and 1024 by 1024 pixels; fail loudly here
    # rather than shipping an invalid entry.
    if SOURCE.stat().st_size > 1_048_576:
        raise SystemExit(f"picture over the 1 MiB gate: {SOURCE.stat().st_size} bytes")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    if target.stat().st_size != SOURCE.stat().st_size:
        raise SystemExit("copied picture is incomplete")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
