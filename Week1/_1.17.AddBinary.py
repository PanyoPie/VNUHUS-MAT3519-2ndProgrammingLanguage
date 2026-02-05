def add(a, b):
    a = a[::-1].strip()
    b = b[::-1].strip()
    l = max(len(a), len(b))
    
    a += "0" * (l - len(a))
    b += "0" * (l - len(b))
    
    r = ""
    
    nho = 0
    for i in range(l):
        t = int(a[i]) + int(b[i]) + nho
        
        if t == 3:
            r += "1"
            nho = 1
        elif t == 2:
            r += "0"
            nho = 1
        else:
            r += str(t)
            nho = 0
        
    if nho:
        r += "1"
    
    return r[::-1]