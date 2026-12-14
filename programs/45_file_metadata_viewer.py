from pathlib import Path
from datetime import datetime
p=Path(input("File: ")).expanduser()
if not p.is_file(): raise SystemExit("File not found")
s=p.stat()
print("Name:",p.name,"Extension:",p.suffix,"Bytes:",s.st_size,"Modified:",datetime.fromtimestamp(s.st_mtime))
