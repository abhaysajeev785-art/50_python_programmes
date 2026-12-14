from pathlib import Path
p=Path(input("Log file: ")); count=0
with p.open(errors="replace") as f:
 for n,line in enumerate(f,1):
  if "failed" in line.lower() and ("login" in line.lower() or "auth" in line.lower()):
   print(n,line.rstrip()); count+=1
print("Events:",count)
