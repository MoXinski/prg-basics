def f(s1,s2):
    counts1=0
    counts2=0
    for char in s1:
        if char == '3':
            counts1 += 1
        elif char == '4':
            counts1 += 1
        elif char == '5':
            counts1 += 1
    for char in s2:
        if char == '3':
            counts2 += 1
        elif char == '4':
            counts2 += 1
        elif char == '5':
            counts2 += 1
    if counts1 > counts2:
        return 1
    elif counts1 < counts2:
        return 2
    elif counts1 == counts2:
        return 0
