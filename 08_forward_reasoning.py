# Function-free first-order Horn rules.
# Each atom is (predicate, argument, ...).
facts = {('Student', 'Asha'), ('Enrolled', 'Asha', 'AI'),
         ('Completed', 'Asha', 'Project1'),
         ('Approved', 'Project1')}
rules = [([('Student', '?x'), ('Enrolled', '?x', 'AI'),
           ('Completed', '?x', '?p'), ('Approved', '?p')],
          ('Eligible', '?x'))]

def match(pattern, fact, sub):
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    sub = sub.copy()
    for p, f in zip(pattern[1:], fact[1:]):
        if p.startswith('?'):
            if p in sub and sub[p] != f: return None
            sub[p] = f
        elif p != f: return None
    return sub

def bindings(body, known, sub):
    if not body:
        yield sub
        return
    for f in known:
        m = match(body[0], f, sub)
        if m is not None:
            yield from bindings(body[1:], known, m)

def forward_chain(facts, rules, query):
    known = set(facts)
    while query not in known:
        new = set()
        for body, head in rules:
            for sub in bindings(body, known, {}):
                new.add(tuple(sub.get(x, x) for x in head))
        new -= known
        if not new: return False
        for f in sorted(new): print('Derived:', f)
        known |= new
    return True

print('Query proved:', forward_chain(facts, rules,
                                   ('Eligible', 'Asha')))
