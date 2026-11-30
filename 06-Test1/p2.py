def f(thing, rinse, spin):
    count = 0
    if thing == 'J':
        count += 40
    elif thing == 'U':
        count += 70
    elif thing == 'S':
        count += 20
    if rinse == True:
        count += 15
    if spin == True:
        count += 9
    return count
