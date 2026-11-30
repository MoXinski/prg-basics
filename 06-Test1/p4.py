def f(n):
    a = ''
    k=0
    for i in range(0,n):
        a += '*'
        k+=1
        if n >=2 and k<n:
            a+='/'
    else: 
        return a
