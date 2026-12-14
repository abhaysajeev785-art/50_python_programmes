import json
from pathlib import Path
p=Path("contacts.json"); data=json.loads(p.read_text()) if p.exists() else {}
name=input("Name: "); data[name]=input("Phone: "); p.write_text(json.dumps(data,indent=2))
print(json.dumps(data,indent=2))
