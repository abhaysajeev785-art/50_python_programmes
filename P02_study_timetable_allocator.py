"""P02 - Study timetable allocator"""
def main():
    days = int(input("Number of days to plan: "))
    if days <= 0: raise ValueError("Days must be positive.")
    weekly = {}
    for day in range(days):
        name = input(f"Day {day + 1} name: ")
        committed = float(input("Committed hours: "))
        if not 0 <= committed <= 24: raise ValueError("Hours must be 0 to 24.")
        weekly[name] = 24 - committed
    print("\nAvailable study hours:")
    for day, hours in weekly.items(): print(f"{day}: {hours:.1f}")
    print(f"Total available: {sum(weekly.values()):.1f} hours")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)