"""P23 - Ticket booking estimate; assumed child < 12, adult 12-59, senior >= 60."""
def main():
    quantity = int(input("Number of tickets: "))
    if quantity <= 0: raise ValueError("Quantity must be positive.")
    total = 0
    for i in range(quantity):
        age = int(input(f"Age of passenger {i + 1}: "))
        if age < 0: raise ValueError("Age cannot be negative.")
        price = 50 if age < 12 else 100 if age < 60 else 70
        total += price
    print(f"Total ticket cost: {total:.2f}")
    print("Assumed prices: child 50, adult 100, senior 70.")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)