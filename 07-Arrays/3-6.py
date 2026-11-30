arr = [-15, 8, -31, 47, -2, 19]

max_value = arr[0]
min_value = arr[0]
for value in arr:
    if value > max_value:
        max_value = value
    if value < min_value:
        min_value = value

print('Array:', arr)
print('Maximum:', max_value)
print('Minimum:', min_value)
