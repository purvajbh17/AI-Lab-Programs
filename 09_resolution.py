from itertools import product, combinations

# First-order clauses in CNF, with no function symbols.
# Literal: (positive, predicate, arguments...).
# Universally quantified variables start with '?'.
KB = [
    [(True, 'Human', 'Socrates')],
    [(False, 'Human', '?x'), (True, 'Mortal', '?x')]
]
query = (True, 'Mortal', 'Socrates')

def negate(lit):
    return (not lit[0],) + lit[1:]

def ground(clause, constants):
    vs = sorted({a for lit in clause for a in lit[2:]
                 if a.startswith('?')})
    for values in product(constants, repeat=len(vs)):
        sub = dict(zip(vs, values))
        yield frozenset(tuple(sub.get(a, a) for a in lit)
                        for lit in clause)

def resolution(kb, query):
    # Ground the finite Herbrand universe, then resolve.
    all_clauses = kb + [[negate(query)]]
    constants = sorted({a for c in all_clauses for lit in c
                        for a in lit[2:] if not a.startswith('?')})
    clauses = {g for c in all_clauses
               for g in ground(c, constants or ['c0'])}
    while True:
        new = set()
        for a, b in combinations(clauses, 2):
            for lit in a:
                opposite = negate(lit)
                if opposite in b:
                    r = (a-{lit}) | (b-{opposite})
                    if not r: return True
                    if not any(negate(x) in r for x in r):
                        new.add(r)
        if new <= clauses: return False
        clauses |= new

print('Query proved:', resolution(KB, query))
