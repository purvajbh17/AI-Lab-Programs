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

def dfs(start, goal):
    stack, parent = [start], {start: None}
    while stack:
        state = stack.pop()
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]
        for n in reversed(list(neighbors(state))):
            if n not in parent:
                parent[n] = state
                stack.append(n)
    return None

show(dfs(START, GOAL))
