def inputMatrix():
    m = []
    
    a = input().strip()
    while a:
        m.append(list(map(int, a.split("\t"))))
        a = input().strip()
    
    return m

def transpose(m):
    n = len(m)
    for i in range(n):
        for j in range(i + 1, n):
            tmp = m[i][j]
            m[i][j] = m[j][i]
            m[j][i] = tmp
    
    return m
    
def printMatrix(t):
    for i in t:
        for j in i:
            print(j, end=" ")
        print()


m = inputMatrix()
t = transpose(m)
printMatrix(t)
    	 	  	 		      	     		   	       	 	
