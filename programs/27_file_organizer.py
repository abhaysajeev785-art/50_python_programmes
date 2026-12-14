from pathlib import Path
folder=Path(input("Folder: ")).expanduser()
for f in list(folder.iterdir()):
 if f.is_file():
  dest=folder/(f.suffix[1:].lower() or "no_extension"); dest.mkdir(exist_ok=True)
  if not (dest/f.name).exists(): f.rename(dest/f.name); print("Moved",f.name)
