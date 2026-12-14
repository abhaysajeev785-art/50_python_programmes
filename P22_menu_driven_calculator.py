"""P22 - Menu-driven calculator"""
def main():
    print("1 Add  2 Subtract  3 Multiply  4 Divide")
    choice = input("Choice: ")
    a, b = float(input("First number: ")), float(input("Second number: "))
    if choice == "1": result = a + b
    elif choice == "2": result = a - b
    elif choice == "3": result = a * b
    elif choice == "4":
        if b == 0: raise ValueError("Division by zero is not allowed.")
        result = a / b
    else: raise ValueError("Choose 1, 2, 3 or 4.")
    print("Result:", result)
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)