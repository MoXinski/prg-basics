arr = [3.5, 7.2, 1.8, 9.4, 5.0, 6.6, 2.1]
value = float(input('Enter value: '))

count = 0
for x in arr:
    if x > value:
        count += 1

print('Array:', arr)
print(f'Number of elements greater than {value}:', count)
