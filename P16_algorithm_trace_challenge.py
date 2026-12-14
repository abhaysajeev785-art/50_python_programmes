"""P16 - Arithmetic expression calculator with stepwise trace.
Accepts two numbers and one operator to keep evaluation safe."""
def main():
    a = float(input("First number: "))
    op = input("Operator (+, -, *, /): ").strip()
    b = float(input("Second number: "))
    if op == "+": result = a + b
    elif op == "-": result = a - b
    elif op == "*": result = a * b
    elif op == "/":
        if b == 0: raise ValueError("Cannot divide by zero.")
        result = a / b
    else: raise ValueError("Unsupported operator.")
    print("Trace:")
    print(f"Step 1: read a = {a}, operator = {op}, b = {b}")
    print(f"Step 2: apply {a} {op} {b}")
    print(f"Step 3: result = {result}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)