import os

ENTRY = "Nice, the tests pass now — mostly because you deleted the one that was catching the bug."

assert len(ENTRY) <= 280

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
