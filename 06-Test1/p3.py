def f(passw):
    if len(passw) >= 6:
        count=0
        k=0
        i = 0
        for char in passw:
            while i < len(passw):
                if char == passw[i] and passw[i]!=passw[k]:
                    count+=1
                i+=1
            k+=1
        if count == 0:
            return True
        else:
            return False
    else:
        return False
