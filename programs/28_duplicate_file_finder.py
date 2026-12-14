from pathlib import Path
import hashlib
seen={}
for f in Path(input("Folder: ")).rglob("*"):
 if f.is_file():
  h=hashlib.sha256(f.read_bytes()).hexdigest()
  if h in seen: print("Duplicate:",f,"matches",seen[h])
  else: seen[h]=f
