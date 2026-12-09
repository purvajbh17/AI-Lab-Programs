import random

N = 8

def cost(s):
    return sum(s[i] == s[j] or abs(s[i]-s[j]) == j-i
               for i in range(N) for j in range(i+1, N))

def show(s):
    if s is None:
        print('Solution not found')
        return
    for r in range(N):
        print(' '.join('Q' if s[c] == r else '.'
                       for c in range(N)))
    print('Attacking pairs:', cost(s))

import math

def anneal():
    for _ in range(30):
        s = [random.randrange(N) for _ in range(N)]
        t = 10.0
        while t > 0.001:
            if cost(s) == 0: return s
            n = s[:]
            c = random.randrange(N)
            n[c] = random.randrange(N)
            delta = cost(n) - cost(s)
            if delta <= 0 or random.random() < math.exp(-delta/t):
                s = n
            t *= 0.995
        if cost(s) == 0: return s
    return None

random.seed(42)
show(anneal())
