"""P04 - Household budget decomposition"""
def main():
    income = float(input("Monthly income: "))
    if income < 0: raise ValueError("Income cannot be negative.")
    categories = {}
    n = int(input("Number of spending categories: "))
    if n < 0: raise ValueError("Category count cannot be negative.")
    for _ in range(n):
        name = input("Category name: ").strip()
        amount = float(input(f"Amount for {name}: "))
        if not name or amount < 0: raise ValueError("Use a name and non-negative amount.")
        categories[name] = categories.get(name, 0) + amount
    spent = sum(categories.values())
    for name, amount in categories.items(): print(f"{name}: {amount:.2f}")
    print(f"Total spent: {spent:.2f}\nBalance: {income - spent:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)