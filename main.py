"""Write one smart-fridge group-chat line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Family group chat, 2:04 AM: fourth visit tonight — the cheesecake "
    "has filed a restraining order and the pickles are pretending they "
    "don't know him."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 180
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
