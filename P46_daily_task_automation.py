"""P46 - Daily task automation; dates must use YYYY-MM-DD."""
from datetime import date
def main():
    today = date.today()
    filename = input("Task file (default tasks.csv): ").strip() or "tasks.csv"
    pending, overdue, completed = [], [], []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line: continue
            parts = line.split(",", 2)
            if len(parts) != 3: print("Skipping malformed line:", line); continue
            title, due_text, status = [part.strip() for part in parts]
            due = date.fromisoformat(due_text)
            if status.lower() == "done": completed.append(title)
            elif due < today: overdue.append(title)
            else: pending.append(title)
    print("Overdue:", overdue)
    print("Pending:", pending)
    print("Completed:", completed)
    # CSV line format: task title,YYYY-MM-DD,pending/done
if __name__ == "__main__":
    try: main()
    except (ValueError, OSError) as e: print("Error:", e)