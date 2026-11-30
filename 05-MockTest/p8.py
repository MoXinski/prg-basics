def f(palindrom):
    i = len(palindrom)-1
    w=''
    while i>=0:
        w += palindrom[i]
        i-=1
    if(w==palindrom):
        return True
    else:
        return False