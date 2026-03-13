def isMagicSquare(m):
    mainDiag = 0
    subDiag = 0
    
    l = len(m)
    
    total = sum(list(range(1, l**2 + 1)))
    for i in m:
        for j in i:
            total -= j
    
    if total != 0:
        return False
    
    if l == 0:
        return True
    
    for i in range(l - 1):
        if sum(m[i]) != sum(m[i + 1]):
            return False
    
        if sum(map(lambda x: x[i], m)) != sum(map(lambda x: x[i + 1], m)):
            return False

    for i in range(l):
        mainDiag += m[i][i]
        subDiag += m[i][l - i - 1]
    
    return mainDiag == subDiag

def inputMatrix():
    m = []
    
    a = input().strip()
    while a:
        m.append(list(map(int, a.split("\t"))))
        a = input().strip()
    
    return m	 	  	 		      	     		   	       	 	
