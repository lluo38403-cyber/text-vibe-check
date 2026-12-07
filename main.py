"""Vibe check entry: one sentence describing the vibe my codebase gives off."""

# The entry below is one hand-written sentence, kept exactly as submitted.
import os

ENTRY = "My codebase smells like a thrift-store server room: half the functions wear someone else's name tags, and the comments apologize in three different tenses."

OUT_DIR = "/output"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
