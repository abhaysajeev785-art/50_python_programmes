"""P36 - Matrix read and display using nested lists"""
def main():
    rows = int(input("Rows: "))
    cols = int(input("Columns: "))
    if rows <= 0 or cols <= 0: raise ValueError("Dimensions must be positive.")
    matrix = []
    for i in range(rows):
        row = [float(x) for x in input(f"Row {i + 1} ({cols} values): ").split()]
        if len(row) != cols: raise ValueError(f"Enter exactly {cols} values.")
        matrix.append(row)
    print("Matrix:")
    for row in matrix: print(" ".join(f"{x:8.2f}" for x in row))
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)