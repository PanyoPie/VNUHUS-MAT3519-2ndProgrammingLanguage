# Chương trình in tam giác PASCAL
def c(k, n):
    a = [1] * (n + 1)
    for i in range(2, n + 1):
        a[i] = a[i - 1] * i
    
    return a[n] // (a[k] * a[n - k])

m = int(input())
for i in range(0, m + 1):
    for j in range(0, i + 1):
        print(c(j, i), end=" ")
    print()