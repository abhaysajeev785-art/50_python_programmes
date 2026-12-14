from pathlib import Path
p=Path(input("File: ")); term=input("Phrase: ").casefold()
with p.open(errors="replace") as f:
 for n,line in enumerate(f,1):
  if term in line.casefold(): print(n,line.rstrip())
