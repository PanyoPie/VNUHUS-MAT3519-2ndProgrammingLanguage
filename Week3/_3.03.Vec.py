def cosineb2v(u, v):
    return sum([u[i] * v[i] for i in range(len(u))]) / (sum([i**2 for i in u]) * sum([i**2 for i in v]))**0.5