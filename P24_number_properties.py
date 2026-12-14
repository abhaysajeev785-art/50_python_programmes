"""P24 - Number properties: prime/composite test"""
def main():
    n = int(input("Enter a positive integer: "))
    if n <= 0: raise ValueError("Enter a positive integer.")
    if n == 1: print("1 is neither prime nor composite.")
    else:
        prime = True
        for divisor in range(2, int(n ** 0.5) + 1):
            if n % divisor == 0:
                prime = False
                break
        print("Prime" if prime else "Composite")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)