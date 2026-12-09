START = (1,2,3,4,0,6,7,5,8)
GOAL = (1,2,3,4,5,6,7,8,0)

def neighbors(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    for dr, dc in [(1,0), (0,1), (0,-1), (-1,0)]:
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = 3*nr + nc
            b = list(state)
            b[i], b[j] = b[j], b[i]
            yield tuple(b)

def show(path):
    if path is None:
        print('No solution')
        return
    print('Moves:', len(path)-1)
    for s in path:
        for i in range(0, 9, 3):
            print(*s[i:i+3])
        print()

def dls(state, goal, limit, path):
    if state == goal: return path
    if limit == 0: return None
    for n in reversed(list(neighbors(state))):
        if n not in path:
            result = dls(n, goal, limit-1, path+[n])
            if result is not None: return result
    return None

def ids(start, goal):
    # The maximum optimal distance for a solvable 8-puzzle is 31.
    def parity(s):
        a = [x for x in s if x]
        return sum(a[i] > a[j] for i in range(len(a))
                   for j in range(i+1, len(a))) % 2
    if parity(start) != parity(goal): return None
    for limit in range(32):
        result = dls(start, goal, limit, [start])
        if result is not None: return result
    return None

show(ids(START, GOAL))
