def convert(n):
    a = []
    
    while n != 0:
        a.insert(0, n % 2)
        n //= 2
    
    for i in a:
        print(i, end="")