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
