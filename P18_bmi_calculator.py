"""P18 - BMI calculator; numerical result only."""
def main():
    weight = float(input("Weight in kg: "))
    height = float(input("Height in metres: "))
    if weight <= 0 or height <= 0: raise ValueError("Weight and height must be positive.")
    bmi = weight / (height * height)
    print(f"BMI: {bmi:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)