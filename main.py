"""Write a sendable delay estimate followed by a concrete kitchen mishap.

The belt-loop snag escalates into scattered forks without explaining the joke.
Keep the fixed ASCII wording and one LF: together they occupy 130 characters.
"""

import os
from pathlib import Path


ENTRY = (
    "Running 10 minutes late. My belt loop caught the kitchen drawer handle; "
    "the drawer is out and all our forks are under the cooker."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
