"""P42 - Inventory record analysis"""
def main():
    inventory = {}
    count = int(input("Number of products: "))
    if count < 0: raise ValueError("Count cannot be negative.")
    for _ in range(count):
        name = input("Product name: ").strip()
        quantity = int(input("Quantity: "))
        price = float(input("Unit price: "))
        if not name or quantity < 0 or price < 0: raise ValueError("Invalid product data.")
        inventory[name] = {"quantity": quantity, "price": price}
    total_value = 0
    print("\nInventory:")
    for name, item in inventory.items():
        value = item["quantity"] * item["price"]
        total_value += value
        print(f"{name}: {item['quantity']} units x {item['price']:.2f} = {value:.2f}")
    print(f"Total stock value: {total_value:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)