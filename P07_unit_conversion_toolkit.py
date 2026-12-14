"""P07 - Unit conversion toolkit"""
def main():
    print("1 Celsius to Fahrenheit  2 km to miles  3 kg to pounds")
    choice = input("Choose conversion: ")
    value = float(input("Value: "))
    if choice == "1": result, unit = value * 9 / 5 + 32, "F"
    elif choice == "2": result, unit = value * 0.621371, "miles"
    elif choice == "3": result, unit = value * 2.20462, "pounds"
    else: raise ValueError("Choose 1, 2 or 3.")
    print(f"Result: {result:.2f} {unit}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)