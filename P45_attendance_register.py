"""P45 - Attendance register with CSV storage"""
import csv
FILE_NAME = "attendance.csv"
def main():
    records = {}
    try:
        with open(FILE_NAME, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file): records[row["student_id"]] = row["status"]
    except FileNotFoundError: pass
    while True:
        print("\n1 Mark attendance  2 View records  0 Save and exit")
        choice = input("Choice: ")
        if choice == "1":
            sid = input("Student ID: ").strip()
            status = input("Present or Absent (P/A): ").strip().upper()
            if not sid or status not in ("P", "A"): print("Invalid ID or status.")
            else: records[sid] = "Present" if status == "P" else "Absent"
        elif choice == "2":
            for sid, status in sorted(records.items()): print(sid, status)
        elif choice == "0": break
        else: print("Invalid choice.")
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file); writer.writerow(["student_id", "status"])
        for sid, status in sorted(records.items()): writer.writerow([sid, status])
    print("Attendance saved.")
if __name__ == "__main__":
    main()