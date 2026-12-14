# Matrix multiplication
A=[[int(x) for x in input("A row: ").split()] for _ in range(int(input("A rows: ")))]
B=[[int(x) for x in input("B row: ").split()] for _ in range(int(input("B rows: ")))]
if not A or not B or len(A[0])!=len(B): print("Incompatible dimensions")
else: print([[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))])
