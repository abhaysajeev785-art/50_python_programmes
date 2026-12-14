"""P17 - Currency denomination counter; greedy method may not be optimal for every set."""
def main():
    amount = int(input("Whole amount: "))
    denoms = [int(x) for x in input("Denominations, largest first (e.g. 500 200 100): ").split()]
    if amount < 0 or not denoms or any(x <= 0 for x in denoms):
        raise ValueError("Amount and denominations must be positive/non-negative.")
    if denoms != sorted(set(denoms), reverse=True):
        raise ValueError("Enter unique denominations in descending order.")
    remaining = amount
    for note in denoms:
        count, remaining = divmod(remaining, note)
        if count: print(f"{note}: {count}")
    if remaining: print(f"Unpaid remainder: {remaining}")
    else: print("Exact amount represented.")
    print("Note: greedy gives a minimum only for suitable denomination systems.")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)