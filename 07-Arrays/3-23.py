def is_subset(arr1, arr2):
    for x in arr1:
        if x not in arr2:
            return False
    return True


a = [2, 5, 7]
b = [1, 2, 3, 5, 7, 9]
c = [2, 4]

print(a, 'subset of', b, '->', is_subset(a, b))
print(c, 'subset of', b, '->', is_subset(c, b))
