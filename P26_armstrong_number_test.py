"""P26 - Armstrong number test"""
def main():
    n = int(input("Enter a non-negative integer: "))
    if n < 0: raise ValueError("Number cannot be negative.")
    digits = str(n)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    print("Armstrong number" if total == n else "Not an Armstrong number")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)