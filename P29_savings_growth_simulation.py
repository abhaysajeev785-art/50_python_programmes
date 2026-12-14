"""P29 - Savings growth simulation; no interest is included."""
def main():
    deposit = float(input("Monthly deposit: "))
    months = int(input("Number of months: "))
    if deposit < 0 or months < 0: raise ValueError("Deposit and months cannot be negative.")
    balance = 0
    for month in range(1, months + 1):
        balance += deposit
        print(f"Month {month}: {balance:.2f}")
    print(f"Final savings: {balance:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)