"""Entry writer for the Vibe Check bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "My codebase gives off the vibe of a garage band rehearsing in a storage unit: loud, proud, and held together by one extension cord and a TODO from 2021."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
