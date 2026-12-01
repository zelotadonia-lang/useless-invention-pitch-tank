import os

# Entry: one line, 188 chars — The Useless Invention Pitch Tank.
ENTRY = "Meet the Iron That Folds Clothes: it folds your shirt, your curtains, and your cat, in that order. The cat has filed a complaint. We are raising $800K to teach it linen from living things."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
