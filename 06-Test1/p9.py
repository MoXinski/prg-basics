def f(size):
    countm=0
    counts=0
    countl=0
    for char in size:
        if char == 'M':
            countm+=1
        elif char == 'L':
            countl += 1
        elif char == 'S':
            counts += 1
    if countm<countl and countm<counts:
        return 'M'
    elif countl<countm and countl<counts:
        return 'L'
    elif counts<countl and counts<countm:
        return 'S'
    if countm==countl:
        return 'M'
    elif counts==countm:
        return 'S'
