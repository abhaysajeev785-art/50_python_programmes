from pathlib import Path
folder=Path(input("Folder: ")); size=0; count=0
for f in folder.rglob("*"):
 if f.is_file():
  try: size+=f.stat().st_size; count+=1
  except OSError: pass
print("Files:",count,"Bytes:",size,"MB:",round(size/1048576,2))
