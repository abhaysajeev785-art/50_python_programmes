"""P08 - Pattern spotting in expenses"""
from collections import Counter
def main():
    values = [float(x) for x in input("Enter expenses separated by spaces: ").split()]
    if not values or any(x < 0 for x in values): raise ValueError("Enter non-negative expenses.")
    counts = Counter(values)
    repeated = {amount: count for amount, count in counts.items() if count > 1}
    print("Repeated values:", repeated or "None")
    print("Sequence:", values)
    if len(values) > 1:
        change = values[-1] - values[0]
        print("Overall trend:", "increasing" if change > 0 else "decreasing" if change < 0 else "unchanged")
    print(f"Average expense: {sum(values) / len(values):.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)