"""What Your Phone Battery Really Thinks of You Wins: one verdict line.

Writes the entry to /output/entry.txt. The battery at 3% lists the
day's evidence — a 6:42 a.m. flashlight left on in a pocket, 214
sunset photos, one charger left at Dina's — and resigns instead
of dying.
"""

import os

LINE = "At 3%, after your 6:42 a.m. flashlight-in-pocket, 214 sunset photos, and one charger left at Dina's, I am not dying—I am resigning."
MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words")


def word_count(line: str) -> int:
    return len(line.split())


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != LINE:
            raise IOError(f"written entry does not match LINE in {OUTPUT_PATH}")
    print(
        f"Entry written: {len(LINE)} chars, {word_count(LINE)} words "
        f"to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
