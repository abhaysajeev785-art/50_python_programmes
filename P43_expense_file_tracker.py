"""P43 - Expense file tracker using CSV"""
import csv
from collections import defaultdict
FILE_NAME = "expenses.csv"
def main():
    totals = defaultdict(float)
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if file.tell() == 0: writer.writerow(["category", "description", "amount"])
        while input("Add an expense? (y/n): ").strip().lower() == "y":
            category = input("Category: ").strip()
            description = input("Description: ").strip()
            amount = float(input("Amount: "))
            if not category or amount < 0: raise ValueError("Category required; amount non-negative.")
            writer.writerow([category, description, amount])
    with open(FILE_NAME, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file): totals[row["category"]] += float(row["amount"])
    print("Totals by category:")
    for category, amount in sorted(totals.items()): print(f"{category}: {amount:.2f}")
if __name__ == "__main__":
    try: main()
    except (ValueError, OSError) as e: print("Error:", e)