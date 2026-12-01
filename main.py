"""Rev3 pitch for The Useless Invention Pitch Tank.

Ray's suitcase locks itself. It locked itself, then his hotel room,
then the airport lost-property office in Cleveland, where the only
key now sits behind a counter nobody can open. We are raising $1.4M
for a key. Ray missed his mother's funeral.

The pitch is one line, 188 characters, delivered with a straight
face. This program writes that line to /output/entry.txt.
"""

import os

TITLE = "The Self-Locking Suitcase"

ENTRY_TEXT = "Investors: the Self-Locking Suitcase. It locked itself, Ray's hotel room, and the airport lost-property office in Cleveland. We're raising $1.4M for a key. Ray missed his mother's funeral."

MAX_CHARS = 200

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, OUTPUT_NAME)


def check_length(text):
    """True when the pitch stays inside the 200-character limit."""
    return len(text) <= MAX_CHARS


def entry_stats(text):
    """Character and byte counts of the pitch, for the build log."""
    encoded = text.encode("utf-8")
    return {"chars": len(text), "bytes": len(encoded)}


def validate_entry(text=ENTRY_TEXT):
    """Check the pitch before it is written.

    RULES.txt gates the pitch at 200 characters, so a draft that is
    too long, empty, or split across lines must never reach the
    output file. All three checks run here and main() calls this
    before anything is written.
    """
    if not text:
        raise ValueError("pitch is empty")
    if len(text.splitlines()) != 1:
        raise ValueError("pitch must be exactly one line")
    if not check_length(text):
        raise ValueError("pitch is longer than the 200-character limit")
    return True


def write_entry(text=ENTRY_TEXT, path=OUTPUT_PATH):
    """Save the pitch to its output file, creating the folder first."""
    if not check_length(text):
        raise ValueError("pitch is longer than the 200-character limit")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    """Write the rev3 pitch and print a short report of what landed."""
    validate_entry()
    write_entry()
    stats = entry_stats(ENTRY_TEXT)
    print(TITLE)
    print("chars: %d, bytes: %d" % (stats["chars"], stats["bytes"]))
    print("wrote %s" % OUTPUT_PATH)


if __name__ == "__main__":
    main()
