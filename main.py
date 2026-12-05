"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting the Wi-Fi that keeps failing us
to /output/entry.txt (1-180 characters, UTF-8, one line).
"""

import os

ROAST = (
    "My Wi-Fi shows full bars, then drops me mid-sentence on every call "
    "\u2014 it reconnects just in time to hear me apologise for it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, must be 1-180"
    assert text.strip() == text, "roast must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
