"""P19 - Student grade classifier; default thresholds are editable assumptions."""
def grade(mark):
    if not 0 <= mark <= 100: raise ValueError("Mark must be from 0 to 100.")
    if mark >= 90: return "A+"
    if mark >= 80: return "A"
    if mark >= 70: return "B"
    if mark >= 60: return "C"
    if mark >= 50: return "D"
    return "F"
def main():
    mark = float(input("Enter mark (0-100): "))
    print("Grade:", grade(mark))
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)