# Matrix multiplication: Number of columns of A = Number of rows of B

# A = [[1, 2],
#      [3, 4]]

# B = [[5, 6],
#      [7, 8]]

# Two thumb rules:
# 1. Validity Condition: Number of columns of A = Number of rows of B
# 2. Resultant Matrix: Rows of A * Columns of B

# Take size of matrices
r1: int = int(input("Enter rows of Matrix A: "))
c1: int = int(input("Enter columns of Matrix A: "))

r2: int = int(input("Enter rows of Matrix B: "))
c2: int = int(input("Enter columns of Matrix B: "))

# Check if multiplication is possible
if c1 != r2:
    print("Matrix multiplication not possible!")
else:
    # Input Matrix A
    print("\nEnter elements of Matrix A:")
    A: list = []
    for i in range(r1):
        row: list = []
        for j in range(c1):
            val = int(input(f"A[{i}][{j}]: "))
            row.append(val)
        A.append(row)

    # Input Matrix B
    print("\nEnter elements of Matrix B:")
    B = []
    for i in range(r2):
        row = []
        for j in range(c2):
            val = int(input(f"B[{i}][{j}]: "))
            row.append(val)
        B.append(row)

    # Initialize result matrix with 0
    result = []
    for i in range(r1):
        row = []
        for j in range(c2):
            row.append(0)
        result.append(row)


# A = [[1, 2],
#      [3, 4]]

# B = [[5, 6],
#      [7, 8]]

    # Matrix multiplication logic
    for i in range(r1):
        print(f'i: {i}')
        for j in range(c2):
            print(f'j: {j}')
            for k in range(c1):
                print(f'k: {k}')
                result[i][j] = result[i][j] + A[i][k] * B[k][j]

    # Display result
    print("\nResultant Matrix:")
    for row in result:
        print(row)