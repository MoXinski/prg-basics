def f(a,b):
    suma = 0
    s = ''
    for i in range(a,b+1):
        s = str(i)
        l = len(s)
        if l==2:
            suma += i
    return suma