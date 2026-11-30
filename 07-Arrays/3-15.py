def occurs(number, array):
    for value in array:
        if value == number:
            return True
    return False


arr = [15, 38, 7, 23, 14]
number = int(input('Number: '))

print('Array:', ' '.join(str(x) for x in arr))
if occurs(number, arr):
    print(f'Result: number {number} appears in the array')
else:
    print(f'Result: number {number} does not appear in the array')
