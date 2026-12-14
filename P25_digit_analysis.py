"""P25 - Digit analysis using a loop"""
def main():
    number = int(input("Enter a non-negative integer: "))
    if number < 0: raise ValueError("Number cannot be negative.")
    temp, total, count, reverse = number, 0, 0, 0
    if temp == 0: count = 1
    while temp > 0:
        digit = temp % 10
        total += digit
        reverse = reverse * 10 + digit
        count += 1
        temp //= 10
    print(f"Digit count: {count}\nDigit sum: {total}\nReversed number: {reverse}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)