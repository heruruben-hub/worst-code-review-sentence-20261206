"""Worst code-review sentence entry.

The line works by opening with praise, then undercutting it: the tests
only pass because the failing one was deleted, which is exactly the
kind of backhanded compliment that makes a review sting.
"""

import os

ENTRY = "Nice, the tests pass now — mostly because you deleted the one that was catching the bug."

# Character gate: the competition caps entries at 280 characters.
assert len(ENTRY) <= 280

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
