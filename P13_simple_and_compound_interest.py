"""P13 - Simple and compound interest; annual compounding assumed."""
def main():
    p = float(input("Principal: "))
    rate = float(input("Annual rate (%): "))
    years = float(input("Time (years): "))
    if min(p, rate, years) < 0: raise ValueError("Inputs cannot be negative.")
    simple = p * rate * years / 100
    compound = p * ((1 + rate / 100) ** years - 1)
    print(f"Simple interest: {simple:.2f}; amount: {p + simple:.2f}")
    print(f"Compound interest: {compound:.2f}; amount: {p + compound:.2f}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)