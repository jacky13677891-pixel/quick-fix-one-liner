"""Write the Quick Fix, Three Days Later entry to /output/entry.txt."""
import os

# The line is built from short pieces so the file stays easy to read.
PARTS = [
    "Day 3 update: the one-line fix",
    "is now a new architecture,",
    "the old bug has a memorial page,",
    "and everything works except",
    "the thing I was fixing.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 199, "entry must be 1 to 199 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
