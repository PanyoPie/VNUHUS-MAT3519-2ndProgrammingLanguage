n = int(input())

for i in range(1, n - 1):
    for j in range(i + 1, n):
        for k in range(j + 1, n + 1):
            if i**2 + j**2 == k**2:
                print(f"({i}, {j}, {k})")