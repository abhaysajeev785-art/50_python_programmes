"""P30 - Debugging investigation.
Corrected example: loop boundary and condition now handle all marks in range.
Original defect example: using range(1, len(marks)) skipped the first item.
"""
def classify_marks(marks):
    results = []
    for mark in marks:  # Fix: iterate over every mark.
        if not 0 <= mark <= 100:
            results.append("Invalid")
        elif mark >= 50:
            results.append("Pass")
        else:
            results.append("Fail")
    return results

def main():
    marks = [45, 50, 75, 100, -2, 101]
    expected = ["Fail", "Pass", "Pass", "Pass", "Invalid", "Invalid"]
    actual = classify_marks(marks)
    print("Input marks:", marks)
    print("Results:", actual)
    print("Expected:", expected)
    print("Tests passed:", actual == expected)
    print("Debug note: iterating directly over the list prevents skipping index 0.")
if __name__ == "__main__":
    main()