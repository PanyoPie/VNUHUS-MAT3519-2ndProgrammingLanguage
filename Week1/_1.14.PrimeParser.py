def parse(n):
    a = [True] * (n + 2)
    a[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if a[i]:
            for j in range(i**2, n + 1, i):
                a[j] = False

    num = n
    p = 2
    r = []
    while n != 1:
        while n % p == 0:
            n //= p
            r.append(p)
        
        p += 1
        while not a[p]:
            p += 1
    
    print(f"{num} = ", end="")
    for i in range(len(r)):
        print(r[i], end="")
        if i != len(r) - 1:
            print(" x ", end="")
        