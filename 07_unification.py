# Variables start with '?'; tuples represent compound terms.
def apply(t, sub):
    if var(t) and t in sub:
        return apply(sub[t], sub)
    if isinstance(t, tuple):
        return tuple(apply(x, sub) for x in t)
    return t

def var(t):
    return isinstance(t, str) and t.startswith('?')

def occurs(v, t):
    return v == t or (isinstance(t, tuple) and
                      any(occurs(v, x) for x in t))

def unify(a, b, sub=None):
    sub = {} if sub is None else sub.copy()
    a, b = apply(a, sub), apply(b, sub)
    if a == b: return sub
    if var(a):
        if occurs(a, b): return None
        sub[a] = b
    elif var(b):
        return unify(b, a, sub)
    elif isinstance(a, tuple) and isinstance(b, tuple):
        if len(a) != len(b) or a[0] != b[0]: return None
        for x, y in zip(a[1:], b[1:]):
            sub = unify(x, y, sub)
            if sub is None: return None
    else:
        return None
    return {v: apply(t, sub) for v, t in sub.items()}

a = ('Eats', '?x', '?y')
b = ('Eats', 'Riya', 'Apple')
sub = unify(a, b)
print('Substitution:', sub)
if sub is not None:
    print('Unified expression:', apply(a, sub))
