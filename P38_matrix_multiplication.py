"""P38 - Matrix multiplication using three nested loops"""
def read_matrix(rows, cols, label):
    data = []
    for i in range(rows):
        row = [float(x) for x in input(f"{label} row {i + 1}: ").split()]
        if len(row) != cols: raise ValueError(f"Enter {cols} values per row.")
        data.append(row)
    return data
def main():
    r1, c1 = int(input("A rows: ")), int(input("A columns: "))
    r2, c2 = int(input("B rows: ")), int(input("B columns: "))
    if min(r1, c1, r2, c2) <= 0 or c1 != r2:
        raise ValueError("Positive dimensions required and A columns must equal B rows.")
    a, b = read_matrix(r1, c1, "A"), read_matrix(r2, c2, "B")
    result = [[0 for _ in range(c2)] for _ in range(r1)]
    for i in range(r1):
        for j in range(c2):
            for k in range(c1): result[i][j] += a[i][k] * b[k][j]
    for row in result: print(" ".join(f"{x:g}" for x in row))
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)