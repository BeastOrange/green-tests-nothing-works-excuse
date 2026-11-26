"""Green Tests, Nothing Works: The Excuse Contest entry.

Generates a one-line excuse for green unit tests when nothing works:
"All tests pass. I checked — the app does nothing, and it does nothing perfectly."

Contest gate requirements:
- Output must be 1-140 characters
- UTF-8 encoded without trailing newline
- Written to /output/entry.txt by default

Deterministic execution using Python 3 standard library only,
with no external dependencies and no network access.
"""

import os
from pathlib import Path

ENTRY_TEXT = "All tests pass. I checked \u2014 the app does nothing, and it does nothing perfectly."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
