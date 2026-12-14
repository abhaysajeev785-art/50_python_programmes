"""P12 - Travel fare estimator"""
def main():
    distance = float(input("Distance (km): "))
    rate = float(input("Rate per km: "))
    base = float(input("Base fare: "))
    surcharge = float(input("Fixed surcharge: "))
    if min(distance, rate, base, surcharge) < 0: raise ValueError("Values cannot be negative.")
    print(f"Estimated fare: {base + distance * rate + surcharge:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)