import os

# Entry: one line, 195 chars — The Useless Invention Pitch Tank.
ENTRY = "Investors: the Self-Walking Dog Leash. It walks the dog, the mailman, and Mrs. Kowalski's poodle. The poodle now has a restraining order. We're raising $1.1M to teach it a walk from a kidnapping."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
