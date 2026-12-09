WIN = [(0,1,2), (3,4,5), (6,7,8), (0,3,6),
       (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(b):
    for i, j, k in WIN:
        if b[i] != ' ' and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, depth, maximizing):
    w = winner(b)
    if w == 'X': return 10 - depth
    if w == 'O': return depth - 10
    if ' ' not in b: return 0
    scores = []
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X' if maximizing else 'O'
            scores.append(minimax(b, depth+1, not maximizing))
            b[i] = ' '
    return max(scores) if maximizing else min(scores)

def best_move(b):
    best, move = -float('inf'), None
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X'
            score = minimax(b, 0, False)
            b[i] = ' '
            if score > best:
                best, move = score, i
    return move

def show(b):
    for i in range(0, 9, 3):
        print(' | '.join(b[i:i+3]))

def play():
    b = [' '] * 9
    while True:
        show(b)
        try:
            i = int(input('Choose cell (1-9): ')) - 1
        except ValueError:
            continue
        if not 0 <= i < 9 or b[i] != ' ': continue
        b[i] = 'O'
        if winner(b) or ' ' not in b: break
        b[best_move(b)] = 'X'
        if winner(b) or ' ' not in b: break
    show(b)
    print(winner(b) or 'Draw')

if __name__ == '__main__':
    play()
