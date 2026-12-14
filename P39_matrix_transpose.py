"""P39 - Matrix transpose using nested lists"""
def main():
    rows, cols = int(input("Rows: ")), int(input("Columns: "))
    if rows <= 0 or cols <= 0: raise ValueError("Dimensions must be positive.")
    matrix = []
    for i in range(rows):
        row = [float(x) for x in input(f"Row {i + 1}: ").split()]
        if len(row) != cols: raise ValueError(f"Enter exactly {cols} values.")
        matrix.append(row)
    transposed = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
    print("Transpose:")
    for row in transposed: print(row)
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)