# giải phương trình f(x) = 0, tìm nghiệm xấp xỉ c theo phương pháp chia đôi.
def solver(f, a, b, e=0.000001):
    l = a
    r = b
    
    while l <= r:
        mid = (l + r) / 2
        
        if abs(f(mid)) <= e:
            return mid
        
        if f(l) * f(mid) < 0:
            r = mid
        else:
            l = mid