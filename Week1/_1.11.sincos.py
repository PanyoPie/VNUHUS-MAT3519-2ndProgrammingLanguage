def sinTaylor(x):
    term = x
    n = 0
    r = 0
    
    while abs(term) != 0:
        r += term
        term *= (-1) * x**2 / ((2*n+2)*(2*n+3))
        n += 1

    return r


def cosTaylor(x):
    term = 1
    n = 0
    r = 0
    
    while abs(term) != 0:
        r += term
        term *= (-1) * x**2 / ((2*n+1)*(2*n+2))
        n += 1

    return r