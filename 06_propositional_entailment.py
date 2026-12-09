from itertools import product

# KB: P, P => Q, Q => R
symbols = ['P', 'Q', 'R']

def kb(m):
    p, q, r = (m[s] for s in symbols)
    return p and (not p or q) and (not q or r)

def entails(query):
    for values in product([False, True], repeat=len(symbols)):
        model = dict(zip(symbols, values))
        if kb(model) and not query(model):
            return False
    return True

print('KB entails R:', entails(lambda m: m['R']))
print('KB entails not R:', entails(lambda m: not m['R']))
