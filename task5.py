stroki = 10
stolbsi = 12

matrix = [[0] * (stolbsi + 2) for _ in range(stroki + 2)]

matrix[2][3] = 1
matrix[3][4] = 1
matrix[4][2] = 1
matrix[4][3] = 1
matrix[4][4] = 1
for tick in range(10):
    print(f"Now is tick:{tick}")

    for i in range(1, stroki + 1):
        print(" ".join("#" if matrix[i][j] else "." for j in range(1, stolbsi + 1)))
    print()

    copy_matrix = [stroka[:] for stroka in matrix]

    for i in range(1, stroki + 1):
        for j in range(1, stolbsi + 1):
            sosedi = (
                matrix[i-1][j-1] + matrix[i-1][j] + matrix[i-1][j+1] +
                matrix[i][j-1] + matrix[i][j+1] +
                matrix[i+1][j-1] + matrix[i + 1][j] + matrix[i + 1][j+1]
            )

            if matrix[i][j] == 1:
                if sosedi < 2 or sosedi > 3:
                    copy_matrix[i][j] = 1
            else:
                if sosedi == 3:
                    copy_matrix[i][j] = 1

    matrix = copy_matrix