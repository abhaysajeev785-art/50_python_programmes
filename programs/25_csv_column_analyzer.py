import csv,statistics
with open(input("CSV file: "),newline="") as f: rows=list(csv.DictReader(f))
col=input("Column: ")
values=[float(r[col]) for r in rows if r.get(col,"").strip()]
if values: print("Count",len(values),"Mean",statistics.mean(values),"Median",statistics.median(values))
else: print("No numeric values")
