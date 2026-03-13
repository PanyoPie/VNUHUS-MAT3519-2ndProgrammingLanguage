def solver(a,b,c):
    # Hoàn thiện hàm solver theo yêu cầu trong đề bài
    
    if a == 0:
        if b == 0:
            if c == 0:
                print("VSN")
            else:
                print("VN")
        else:
            print(-c / b)
    else:
        delta = b**2 - 4 * a * c
        
        if delta > 0:
            print((-b - delta**0.5) / (2 * a), (-b + delta**0.5) / (2 * a))
        elif delta == 0:
            print((-b) / (2 * a))
        else:
            print("VN")