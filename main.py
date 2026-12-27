"""Song on Repeat entry: write one personal replay line to /output/entry.txt."""

import os

LINE = (
    "My longest repeat is 'Holocene' by Bon Iver: one rainy Sunday "
    "I looped it 47 times from 9 a.m. while fixing my bike, hitting "
    "restart at the falsetto swell each time the chain slipped."
)


def main() -> None:
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
