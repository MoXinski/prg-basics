def bubblesort(array):
    n = len(array)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array


print(bubblesort([5, 1, 4, 2, 8]))
print(bubblesort([-3, 10, 0, 7, -8, 2]))
print(bubblesort([100, 50, 75, 25, 0]))
