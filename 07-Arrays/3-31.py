def create_2d_arr(x, y):
    return [[0 for j in range(y)] for i in range(x)]


arr = create_2d_arr(3, 5)
for row in arr:
    for value in row:
        print(value, end=' ')
    print()
