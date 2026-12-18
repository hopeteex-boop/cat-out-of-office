"""Cat's Out-of-Office entry.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = "My human is on vacation, so your email has been received, sat on, and slow-blinked at — legally, that's a response. For emergencies, shake the treat bag twice; I'll arrive immediately and pretend it was my idea."


def main() -> None:
    assert LINE, "line must be non-empty"
    assert LINE == LINE.strip(), "line must not be padded"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert len(LINE) <= 280, "line must be at most 280 characters"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
