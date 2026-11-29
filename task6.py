import numpy as np
stroki = 10
stolbsi = 12

matrix = np.zeros((stroki+2, stolbsi+2), dtype=int)

matrix[2, 3] = 1
matrix[3, 4] = 1
matrix[4, 2:5] = 1

for tick in range(10):
    print(f"Now is tick:{tick}")

    for stroka in matrix[1:-1, 1:-1]:
        print(" ".join("#" if j else "." for j in stroka))
    print()

    sosedi = (matrix[:-2, :-2] + matrix[:-2, 1:-1] + matrix[:-2, 2:] +
              matrix[1:-1, :-2] + matrix[1:-1, 2:] +
              matrix[2:, :-2] + matrix[2:, 1:-1] + matrix[2:, 2:]
    )

    center = matrix[1:-1, 1:-1]

    vizili = (center == 1) & ((sosedi == 2) | (sosedi == 3))
    rodilis = (center == 0) & (sosedi == 3)

    new_matrix = np.zeros_like(matrix)
    new_matrix[1:-1, 1:-1] = (vizili | rodilis).astype(int)

    matrix = new_matrix