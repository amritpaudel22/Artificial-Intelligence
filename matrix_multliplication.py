r1 = int(input("Enter number of rows of first matrix: "))
c1 = int(input("Enter number of columns of first matrix: "))

matrix1 = []

print("Enter elements of first matrix:")

for i in range(r1):
    row = []
    for j in range(c1):
        row.append(int(input()))
    matrix1.append(row)

r2 = int(input("Enter number of rows of second matrix: "))
c2 = int(input("Enter number of columns of second matrix: "))

matrix2 = []

print("Enter elements of second matrix:")

for i in range(r2):
    row = []
    for j in range(c2):
        row.append(int(input()))
    matrix2.append(row)

if c1 != r2:
    print("Matrix multiplication is not possible")
else:
    result = []

    for i in range(r1):
        row = []
        for j in range(c2):
            sum = 0
            for k in range(c1):
                sum = sum + matrix1[i][k] * matrix2[k][j]
            row.append(sum)
        result.append(row)

    print("First Matrix:")
    for row in matrix1:
        print(row)

    print("Second Matrix:")
    for row in matrix2:
        print(row)

    print("Result of Matrix Multiplication:")
    for row in result:
        print(row)