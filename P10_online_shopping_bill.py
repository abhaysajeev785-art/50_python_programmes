"""P10 - Online shopping bill
Assumption: delivery is free at/above 1000; otherwise flat 50."""
def main():
    count = int(input("Number of item types: "))
    if count <= 0: raise ValueError("Enter at least one item.")
    subtotal = 0
    for _ in range(count):
        name = input("Item name: ")
        price = float(input(f"Unit price for {name}: "))
        quantity = int(input("Quantity: "))
        if price < 0 or quantity <= 0: raise ValueError("Invalid price or quantity.")
        subtotal += price * quantity
    discount_rate = float(input("Discount percentage: "))
    if not 0 <= discount_rate <= 100: raise ValueError("Discount must be 0-100.")
    discount = subtotal * discount_rate / 100
    delivery = 0 if subtotal >= 1000 else 50
    print(f"Subtotal: {subtotal:.2f}\nDiscount: {discount:.2f}")
    print(f"Delivery: {delivery:.2f}\nPayable: {subtotal - discount + delivery:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)