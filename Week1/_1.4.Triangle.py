# Viết chương trình tính chu vi và diện tích tam giác

a = float(input())
b = float(input())
c = float(input())

if not (a + b > c and b + c > a and c + a > b):
    print("INVALID")
else:
    C = a + b + c
    c2 = C / 2
    S = (c2 * (c2 - a) * (c2 - b) * (c2 - c))**0.5
    
    print("S = ", S, "C = ", C)