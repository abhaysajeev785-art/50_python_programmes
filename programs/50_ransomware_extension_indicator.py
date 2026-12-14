# Defensive scan only: reports suspicious extensions; changes no files.
from pathlib import Path
sus={".locked",".encrypted",".crypt",".wncry"}
folder=Path(input("Folder to inspect: ")).expanduser()
if not folder.is_dir(): raise SystemExit("Folder does not exist")
found=[p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in sus]
for p in found: print("Review:",p)
print("Flagged files:",len(found))
