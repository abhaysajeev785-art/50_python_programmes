"""P11 - Electricity usage estimate; flat tariff is entered by the user."""
def main():
    previous = float(input("Previous meter reading: "))
    current = float(input("Current meter reading: "))
    tariff = float(input("Tariff per unit: "))
    if min(previous, current, tariff) < 0 or current < previous:
        raise ValueError("Readings/tariff must be non-negative and current >= previous.")
    units = current - previous
    print(f"Units consumed: {units:.2f}")
    print(f"Estimated bill: {units * tariff:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)