"""Dots, Then Silence - one line for make.fun."""

import os
from pathlib import Path

LINE = (
    "Those dots vanished, so now I'm rehearsing replies to a message "
    "that may just say 'ok' while my tea goes cold."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
