def f(bin):
    count=0
    for i in bin:
        if(i=='1' or i=='0'):
            count+=1
    if(len(bin)==count):
        return True
    else:
        return False