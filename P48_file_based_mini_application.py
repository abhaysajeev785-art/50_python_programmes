"""P48 - File-based inventory mini application using JSON"""
import json
FILE_NAME = "inventory.json"
def load_data():
    try:
        with open(FILE_NAME, encoding="utf-8") as file: return json.load(file)
    except FileNotFoundError: return {}
def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file: json.dump(data, file, indent=4)
def main():
    inventory = load_data()
    while True:
        print("\n1 Add/update item  2 View inventory  3 Remove item  0 Exit")
        choice = input("Choice: ")
        if choice == "1":
            name = input("Item name: ").strip()
            quantity = int(input("Quantity: "))
            price = float(input("Unit price: "))
            if not name or quantity < 0 or price < 0: print("Invalid item details."); continue
            inventory[name] = {"quantity": quantity, "price": price}
            save_data(inventory)
        elif choice == "2":
            for name, item in inventory.items():
                print(name, item, "Stock value:", item["quantity"] * item["price"])
        elif choice == "3":
            name = input("Item to remove: ").strip()
            if inventory.pop(name, None) is None: print("Item not found.")
            save_data(inventory)
        elif choice == "0": save_data(inventory); break
        else: print("Invalid choice.")
if __name__ == "__main__":
    try: main()
    except (ValueError, OSError, json.JSONDecodeError) as e: print("Error:", e)