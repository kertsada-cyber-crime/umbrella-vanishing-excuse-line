"""One-line excuse from an umbrella that vanished in the rain.

Writes the entry line to /output/entry.txt for make.fun.
"""

import os

LINE = "I didn't vanish — the wind flipped me inside out, a taxi took me in, and honestly, the driver treats me better than you ever did."


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not have leading or trailing spaces"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
