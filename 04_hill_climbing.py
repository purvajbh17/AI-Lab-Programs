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

def hill_climb():
    for _ in range(100):  # Random restarts
        s = [random.randrange(N) for _ in range(N)]
        while cost(s) != 0:
            best, best_cost = s, cost(s)
            for c in range(N):
                for r in range(N):
                    n = s[:]
                    n[c] = r
                    k = cost(n)
                    if k < best_cost:
                        best, best_cost = n, k
            if best_cost == cost(s): break
            s = best
        if cost(s) == 0: return s
    return None

random.seed(42)
show(hill_climb())
