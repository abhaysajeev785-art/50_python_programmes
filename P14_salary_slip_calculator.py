"""P14 - Salary slip calculator"""
def main():
    basic = float(input("Basic salary: "))
    allowances = float(input("Total allowances: "))
    deductions = float(input("Total deductions: "))
    if min(basic, allowances, deductions) < 0: raise ValueError("Amounts cannot be negative.")
    gross = basic + allowances
    if deductions > gross: raise ValueError("Deductions cannot exceed gross pay.")
    print(f"Basic: {basic:.2f}\nAllowances: {allowances:.2f}")
    print(f"Gross pay: {gross:.2f}\nDeductions: {deductions:.2f}")
    print(f"Net salary: {gross - deductions:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)