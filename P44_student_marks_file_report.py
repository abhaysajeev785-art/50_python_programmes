"""P44 - Read student marks from CSV and write a summary report"""
import csv
INPUT_FILE, OUTPUT_FILE = "marks.csv", "marks_report.txt"
def main():
    records = []
    with open(INPUT_FILE, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            name, mark = row["name"].strip(), float(row["mark"])
            if not name or not 0 <= mark <= 100: raise ValueError("Invalid name or mark in CSV.")
            records.append((name, mark))
    if not records: raise ValueError("No student records found.")
    average = sum(mark for _, mark in records) / len(records)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as report:
        report.write("STUDENT MARKS REPORT\n")
        for name, mark in records: report.write(f"{name}: {mark:.2f}\n")
        report.write(f"Class average: {average:.2f}\n")
        report.write(f"Highest mark: {max(m for _, m in records):.2f}\n")
    print(f"Report saved to {OUTPUT_FILE}. Class average: {average:.2f}")
if __name__ == "__main__":
    try: main()
    except (ValueError, KeyError, OSError) as e: print("Error:", e)
    # Input CSV format: name,mark