"""P21 - Parking tariff; assumption: first hour 30, each additional started hour 20."""
def main():
    hours = float(input("Parking duration in hours: "))
    if hours < 0: raise ValueError("Duration cannot be negative.")
    if hours == 0: fee = 0
    else:
        import math
        fee = 30 + max(0, math.ceil(hours) - 1) * 20
    print(f"Parking fee: {fee:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)