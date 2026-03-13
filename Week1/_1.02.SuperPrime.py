# Chương trình kiểm tra một số có phải là số Siêu nguyên tố hay không
# Số siêu nguyên tố là số nguyên tố mà khi bỏ 1 số tùy ý các chữ số bên phải của nó thì phần còn lại vẫn là số nguyên tố

n = int(input())

check = True

if n < 1:
    check = False

while n > 0:
    for i in range(2, n):
        if n % i == 0:
            check = False
            break
    
    if not check:
        break

    n //= 10

print(check)