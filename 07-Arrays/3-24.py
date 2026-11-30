import random


def rand_elem(array):
    return array[random.randint(0, len(array) - 1)]


fruits = ['apple', 'banana', 'cherry', 'plum', 'pear', 'orange']
for i in range(5):
    print(rand_elem(fruits))
