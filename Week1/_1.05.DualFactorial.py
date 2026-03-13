#Viết chương trình tính giai thừa kép của một số nguyên dương N được nhập từ bàn phím
n = int(input())

r = 1
for i in range(1, n + 1):
    if n % 2 == i % 2:
        r *= i

print(f"{n}!! = {r}")