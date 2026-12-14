"""P09 - ATM withdrawal validator
Assumption: withdrawals must be multiples of 100."""
def main():
    balance = float(input("Account balance: "))
    amount = float(input("Withdrawal amount: "))
    if balance < 0 or amount <= 0: raise ValueError("Balance must be non-negative; amount positive.")
    if amount % 100 != 0: print("Declined: enter a multiple of 100.")
    elif amount > balance: print("Declined: insufficient balance.")
    else:
        balance -= amount
        print("Withdrawal approved.")
        print(f"Remaining balance: {balance:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)