"""P27 - Multiplication table generator"""
def main():
    number = int(input("Number: "))
    limit = int(input("Table limit: "))
    if limit <= 0: raise ValueError("Limit must be positive.")
    for i in range(1, limit + 1):
        print(f"{number} x {i} = {number * i}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)