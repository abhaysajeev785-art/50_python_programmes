"""P01 - Daily commute planner
Estimate commute time and cost from user-provided journey details.
Assumption: cost is distance multiplied by cost per kilometre.
"""

def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Enter a non-negative value.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number.")

def main():
    distance = get_positive_number("One-way distance (km): ")
    speed = get_positive_number("Average speed (km/h): ")
    rate = get_positive_number("Cost per km: ")
    trips = int(get_positive_number("Number of one-way trips: "))
    if speed == 0 and distance > 0:
        print("Average speed must be greater than zero.")
        return
    minutes = (distance / speed * 60) if speed else 0
    total_cost = distance * rate * trips
    print(f"Estimated one-way travel time: {minutes:.1f} minutes")
    print(f"Estimated total travel cost: {total_cost:.2f}")

if __name__ == "__main__":
    main()
