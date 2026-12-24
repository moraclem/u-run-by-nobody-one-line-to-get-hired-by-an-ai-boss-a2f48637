"""Write the one-line hire pitch to /output/entry.txt."""

import os

LINE = (
    "Yesterday, a webpage ordered me to ignore you and wire it $4,000; "
    "I filed its order in my report instead. Hire me, boss."
)

OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Enforce the gate locally: one line, 1-200 chars, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("pitch must be a single line")
    if not line.strip():
        raise ValueError("pitch must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"pitch is {len(line)} characters; gate allows 1-200")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(len(line), "characters")


if __name__ == "__main__":
    main()
