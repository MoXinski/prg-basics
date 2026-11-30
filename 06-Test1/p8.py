def f(h,m,s):
    if m==h*60 and s==h*3600 and s==m*60:
        return True
    else:
        return False