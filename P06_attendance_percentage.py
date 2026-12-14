"""P06 - Attendance percentage
Assumption: 75% is the eligibility threshold; change if faculty specifies another."""
def main():
    attended = int(input("Classes attended: "))
    total = int(input("Total classes: "))
    threshold = float(input("Eligibility threshold percentage [75]: ") or 75)
    if total <= 0 or not 0 <= attended <= total or not 0 <= threshold <= 100:
        raise ValueError("Check class counts and threshold.")
    percentage = attended / total * 100
    print(f"Attendance: {percentage:.2f}%")
    print("Eligible" if percentage >= threshold else "Not eligible")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)