"""P40 - Identity and diagonal matrix checks"""
def main():
    n = int(input("Order of square matrix: "))
    if n <= 0: raise ValueError("Order must be positive.")
    matrix = []
    for i in range(n):
        row = [int(x) for x in input(f"Row {i + 1}: ").split()]
        if len(row) != n: raise ValueError(f"Enter {n} integers.")
        matrix.append(row)
    identity = all(matrix[i][j] == (1 if i == j else 0) for i in range(n) for j in range(n))
    diagonal = all(matrix[i][j] == 0 for i in range(n) for j in range(n) if i != j)
    print("Generated identity matrix:")
    for i in range(n): print([1 if i == j else 0 for j in range(n)])
    print("Input is identity:", identity)
    print("Input is diagonal:", diagonal)
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)