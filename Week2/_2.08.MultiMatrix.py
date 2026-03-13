def inputMatrix():
    a, b = map(int, input().split())
    
    m = []
    
    for i in range(a):
        m.append(list(map(int, input().split())))
    
    return m
	
def multiMatrix(m1, m2):
    n = len(m1)
    m = len(m1[0])
    q = len(m2[0])
    
    r = [[0 for _ in range(q)] for _ in range(n)]
    
    for i in range(n):
        for j in range(q):
            t = 0
            for k in range(m):
                t += m1[i][k] * m2[k][j]
                
            r[i][j] = t
    
    return r
	
def printMatrix(m):
    for i in m:
        for j in i:
            print(j, end=" ")
        
        print()

m1 = inputMatrix()
m2 = inputMatrix()

mm = multiMatrix(m1, m2)
printMatrix(mm)	 	  	 		      	     		   	       	 	
