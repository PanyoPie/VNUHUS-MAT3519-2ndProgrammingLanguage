def convert(n):
    n = n.strip()
    r = 0
    for i in range(len(n)):
        r += int(n[len(n) - 1 - i]) * 2**i

    return r