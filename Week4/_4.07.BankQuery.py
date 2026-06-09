balance = 0
q = input().strip().split()

while q:
    a, m = q
    balance += int(m) if a == "D" else -int(m)
    q = input().strip().split()

print(balance)