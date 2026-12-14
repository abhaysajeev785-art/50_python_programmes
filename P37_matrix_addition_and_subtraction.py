"""P37 - Matrix addition and subtraction"""
def read_matrix(rows, cols, label):
    matrix = []
    for i in range(rows):
        row = [float(x) for x in input(f"{label} row {i + 1}: ").split()]
        if len(row) != cols: raise ValueError(f"Each row needs {cols} values.")
        matrix.append(row)
    return matrix
def show(matrix):
    for row in matrix: print(" ".join(f"{x:g}" for x in row))
def main():
    r1, c1 = int(input("A rows: ")), int(input("A columns: "))
    r2, c2 = int(input("B rows: ")), int(input("B columns: "))
    if min(r1, c1, r2, c2) <= 0 or (r1, c1) != (r2, c2):
        raise ValueError("Matrices must have equal positive dimensions.")
    a, b = read_matrix(r1, c1, "A"), read_matrix(r2, c2, "B")
    print("Addition:"); show([[a[i][j] + b[i][j] for j in range(c1)] for i in range(r1)])
    print("Subtraction:"); show([[a[i][j] - b[i][j] for j in range(c1)] for i in range(r1)])
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)