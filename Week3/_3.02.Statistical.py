def mean(s):
    return sum(s) / len(s)

def variance(s):
    e = mean(s)
    return sum(map(lambda x: (x - e)**2, s)) / len(s)

def standarddeviation(s):
    return variance(s)**0.5