def _sorted_copy(arr):
    result = []
    for x in arr:
        result.append(x)
    n = 0
    for _ in result:
        n += 1
    for i in range(n - 1):
        for j in range(n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result, n


def min_max(arr):
    smallest = arr[0]
    largest = arr[0]
    for x in arr:
        if x < smallest:
            smallest = x
        if x > largest:
            largest = x
    return [smallest, largest]


def second_largest(arr):
    largest = min_max(arr)[1]
    second = None
    for x in arr:
        if x != largest and (second is None or x > second):
            second = x
    return second


def value_range(arr):
    smallest, largest = min_max(arr)
    return largest - smallest


def median(arr):
    s, n = _sorted_copy(arr)
    if n % 2 == 1:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2


def to_string(arr):
    result = ''
    first = True
    for x in arr:
        if not first:
            result += '-'
        result += str(x)
        first = False
    return result
