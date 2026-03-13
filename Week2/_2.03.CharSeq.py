s = input()
m = {}

for i in list(s):
    if i not in m:
        m[i] = 1
    else:
        m[i] += 1

print(*(max(m.items(), key=lambda x: x[1])))