"""P05 - Water-use calculator"""
def main():
    uses = {}
    count = int(input("Number of water-use activities: "))
    if count <= 0: raise ValueError("Enter at least one activity.")
    for _ in range(count):
        activity = input("Activity: ").strip()
        litres = float(input("Litres used per day: "))
        if not activity or litres < 0: raise ValueError("Invalid activity or litres.")
        uses[activity] = uses.get(activity, 0) + litres
    for activity, litres in uses.items(): print(f"{activity}: {litres:.2f} L")
    highest = max(uses, key=uses.get)
    print(f"Total: {sum(uses.values()):.2f} L")
    print(f"Highest use: {highest} ({uses[highest]:.2f} L)")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)