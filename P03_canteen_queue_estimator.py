"""P03 - Canteen queue estimator
Assumes one service counter and a constant average service time."""
def main():
    people = int(input("People ahead in queue: "))
    service = float(input("Average service time per person (minutes): "))
    arrivals = int(input("People arriving with you (including you): "))
    if min(people, arrivals) < 0 or service < 0 or arrivals == 0:
        raise ValueError("Counts must be valid and service time non-negative.")
    print(f"Estimated wait: {(people + arrivals - 1) * service:.1f} minutes")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)