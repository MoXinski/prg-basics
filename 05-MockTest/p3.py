def f(s):
    a = s[0]
    i=0
    for char in s:
        f = s.find(" ")
        if(s[i]==s[f]):
            a += s[i+1]
        i+=1
    return a