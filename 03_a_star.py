from heapq import heappush, heappop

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

def misplaced(s):
    return sum(x != 0 and x != GOAL[i]
               for i, x in enumerate(s))

def manhattan(s):
    return sum(abs(i//3 - (x-1)//3) +
               abs(i%3 - (x-1)%3)
               for i, x in enumerate(s) if x)

def astar(start, h):
    pq = [(h(start), 0, start)]
    cost, parent = {start: 0}, {start: None}
    while pq:
        _, g, s = heappop(pq)
        if g != cost[s]: continue
        if s == GOAL:
            path = []
            while s is not None:
                path.append(s)
                s = parent[s]
            return path[::-1]
        for n in neighbors(s):
            if g+1 < cost.get(n, float('inf')):
                cost[n], parent[n] = g+1, s
                heappush(pq, (g+1+h(n), g+1, n))
    return None

for h in (misplaced, manhattan):
    print(h.__name__)
    show(astar(START, h))
