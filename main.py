"""Dots, Then Silence - one-liner entry, revised."""
import os

TEXT = (
    "Those dots vanished, so now I'm rehearsing replies to a message "
    "that may just say 'ok' while my tea goes cold."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
