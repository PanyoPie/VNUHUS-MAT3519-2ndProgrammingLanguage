#Hoàn thiện hàm is_palindrome(p), hàm này thực hiện kiểm tra số nguyên p có phải là số đối xứng hay không, nếu có thì trả lại giá trị True, và ngược lại thì trả lại giá trị False.

def is_palindrome(p):
    s = str(p)
    n = len(s)
    
    for i in range(n // 2):
        if s[i] != s[n - 1 - i]:
            return False
    
    return True