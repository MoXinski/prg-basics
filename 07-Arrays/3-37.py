def transpose_matrix(m):
    rows = len(m)
    cols = len(m[0])
    return [[m[i][j] for i in range(rows)] for j in range(cols)]


def print_matrix(m):
    for row in m:
        for value in row:
            print(value, end=' ')
        print()


matrices = [
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[1, 2, 3, 4, 5], [6, 7, 8, 9, 0]],
    [[5, 6, 7, 8]]
]

for m in matrices:
    print_matrix(transpose_matrix(m))
    print()
