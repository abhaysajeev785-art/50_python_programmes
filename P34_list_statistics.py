"""P34 - List statistics without NumPy"""
def main():
    n = int(input("How many marks? "))
    if n <= 0: raise ValueError("Enter at least one mark.")
    marks = []
    for i in range(n):
        value = float(input(f"Mark {i + 1}: "))
        if not 0 <= value <= 100: raise ValueError("Marks must be 0-100.")
        marks.append(value)
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))
    print("Sum:", sum(marks))
    print("Mean:", sum(marks) / len(marks))
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)