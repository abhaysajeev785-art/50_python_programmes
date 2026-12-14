"""P20 - Scholarship eligibility; assumptions: marks >= 80, income <= 250000, attendance >= 75%."""
def main():
    marks = float(input("Marks percentage: "))
    income = float(input("Annual family income: "))
    attendance = float(input("Attendance percentage: "))
    if not 0 <= marks <= 100 or income < 0 or not 0 <= attendance <= 100:
        raise ValueError("Enter valid percentages and non-negative income.")
    eligible = marks >= 80 and income <= 250000 and attendance >= 75
    print("Eligible for scholarship" if eligible else "Not eligible")
    print("Criteria: marks >= 80%, income <= 250000, attendance >= 75%.")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)