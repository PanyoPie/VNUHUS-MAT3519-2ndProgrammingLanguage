def inputMatrix():
    m = []
    
    a = input().strip()
    while a:
        m.append(list(map(int, a.split("\t"))))
        a = input().strip()
    
    return m


def isUpperTriangleMatrix(m):
    n = len(m)
    for i in range(n):
        for j in range(i - 1):
            if m[i][j] != 0:
                return False
    
    return True
    
m = inputMatrix()
print(isUpperTriangleMatrix(m))