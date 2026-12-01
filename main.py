"""Write the rev3 pitch for The Useless Invention Pitch Tank.

The program takes no input and writes exactly one line to the output
file. The pitch itself lives in ENTRY_TEXT below: the Self-Locking
Suitcase, rev3 winner of the candidate tournament (4-1 calibration
gate over rev2), 188 characters.
"""
import os

# The pitch: one line, 188 characters, naming a made-up object that
# does an ordinary job worse than nothing, straight face throughout.
# A suitcase that locks itself, a hotel room, and a lost-property
# office in Cleveland; Ray missed his mother's funeral.
ENTRY_TEXT = "Investors: the Self-Locking Suitcase. It locked itself, Ray's hotel room, and the airport lost-property office in Cleveland. We're raising $1.4M for a key. Ray missed his mother's funeral."

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, OUTPUT_NAME)

# RULES.txt caps the pitch at 200 characters; the guard below keeps a
# longer draft from ever reaching the output file by accident.
MAX_CHARS = 200


def check_length(text=ENTRY_TEXT):
    """Return True only when the pitch fits inside the 200-char gate."""
    return len(text) <= MAX_CHARS


def entry_stats(text=ENTRY_TEXT):
    """Return the pitch length in characters and bytes, for the log."""
    return {"chars": len(text), "bytes": len(text.encode("utf-8"))}


def write_entry(path=OUTPUT_PATH, text=ENTRY_TEXT):
    """Write the pitch line to the output file, creating its folder."""
    if not check_length(text):
        raise ValueError("pitch exceeds the 200-character gate")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    write_entry()
