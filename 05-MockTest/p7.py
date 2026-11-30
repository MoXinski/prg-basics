def f(n):
    n1 = 0
    n2 = 1
    if n== 1:
        return n1
    elif n == 2:
        return n2
    elif n==3:
        return n1+n2
    else:
        for i in range(3, n+1):
            n3=n1+n2
            n1=n2
            n2=n3
        return n3
        
    