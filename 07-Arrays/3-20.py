import MyArrays

numbers = [7, 3, 8, 5, 2]
smallest, largest = MyArrays.min_max(numbers)

print('Numbers:', ','.join(str(x) for x in numbers))
print('Second largest number:', MyArrays.second_largest(numbers))
print('Difference between largest and smallest:', MyArrays.value_range(numbers))
print('Median:', MyArrays.median(numbers))
print(f'Smallest and largest number: {smallest},{largest}')
print('Numbers as a string:', MyArrays.to_string(numbers))
