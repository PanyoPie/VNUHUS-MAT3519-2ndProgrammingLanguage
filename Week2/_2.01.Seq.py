def isAlt(a):
    for i in range(1, len(a)):
        if a[i] * a[i - 1] > 0:
            return False
    
    return True


def isGrow(a):
    for i in range(1, len(a)):
        if a[i] < a[i - 1]:
            return False
    
    return True


def isMulti(a):
    if len(a) in [0, 1]:
        return True
    
    s = a[1] / a[0]
    for i in range(1, len(a)):
        if abs(a[i] / a[i - 1] - s) > 10e-10:
            return False
    
    return True


def isAdd(a):
    if len(a) in [0, 1]:
        return True
    
    d = a[1] - a[0]
    for i in range(1, len(a)):
        if abs(a[i] - a[i - 1] - d) > 10e-10:
            return False
    
    return True	 	  	 		      	     		   	       	 	
