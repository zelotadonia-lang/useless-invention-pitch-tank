"""Write the rev2 pitch for The Useless Invention Pitch Tank.

The program takes no input and writes exactly one line to the output
file. The pitch itself lives in ENTRY_TEXT below, unchanged from rev2.
"""
import os

# The pitch: one line, 195 characters, naming a made-up object that
# does an ordinary job worse than nothing, straight face throughout.
ENTRY_TEXT = "Investors: the Self-Walking Dog Leash. It walks the dog, the mailman, and Mrs. Kowalski's poodle. The poodle now has a restraining order. We're raising $1.1M to teach it a walk from a kidnapping."

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, OUTPUT_NAME)

# RULES.txt caps the pitch at 200 characters; the guard below keeps a
# longer draft from ever reaching the output file by accident.
MAX_CHARS = 200


def check_length(text=ENTRY_TEXT):
    """Return True only when the pitch fits inside the 200-char gate."""
    return len(text) <= MAX_CHARS


def write_entry(path=OUTPUT_PATH, text=ENTRY_TEXT):
    """Write the pitch line to the output file, creating its folder."""
    if not check_length(text):
        raise ValueError("pitch exceeds the 200-character gate")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    write_entry()
