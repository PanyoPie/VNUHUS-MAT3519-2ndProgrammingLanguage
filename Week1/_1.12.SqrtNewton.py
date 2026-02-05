def sqrt_newton(c):
    EPSILON = 1e-15

    c = int(c)
    t = c
    
    while abs(t - c / t) >= (EPSILON * t):
        if t == c / t:
            return t
        else:
            t = (t + c / t) / 2

    return t