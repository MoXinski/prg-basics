arr = [2, 3, 2, 5, 8, 1, 9, 8]

print('Array:', ' '.join(str(x) for x in arr))
print('Unique elements:', end=' ')
for value in arr:
    if arr.count(value) == 1:
        print(value, end=' ')
print()
