from collections import deque
from itertools import count

kb = [
    [('Owns','A','T1')], [('Missile','T1')],
    [('American','Robert')], [('Enemy','A','America')],
    [('Weapon','?x'), ('~Missile','?x')],
    [('Hostile','?x'), ('~Enemy','?x','America')],
    [('Sells','Robert','?x','A'), ('~Missile','?x'),
     ('~Owns','A','?x')],
    [('Criminal','?x'), ('~American','?x'), ('~Weapon','?y'),
     ('~Sells','?x','?y','?z'), ('~Hostile','?z')]
]
serial = count()

def substitute(x, subs):
    while x in subs:
        x = subs[x]
    return x

def unify(a, b):
    if len(a) != len(b):
        return None
    subs = {}
    for x, y in zip(a,b):
        x, y = substitute(x,subs), substitute(y,subs)
        if x == y:
            continue
        if x.startswith('?'):
            subs[x] = y
        elif y.startswith('?'):
            subs[y] = x
        else:
            return None
    return subs

def rename(clause):
    n = str(next(serial))
    return [(lit[0],) + tuple(x+'_'+n if x.startswith('?') else x
                             for x in lit[1:]) for lit in clause]

def display(clause):
    return ' OR '.join(l[0]+'('+','.join(l[1:])+')'
                       for l in clause) or 'Empty Clause'

def resolution(query):
    neg = ('~'+query[0],) + query[1:]
    queue = deque([([neg], [])])

     while queue:
        clause, path = queue.popleft()
        if not clause:
            for c in path:
                print('Resolved:', display(c))
            return True
        literal = clause[0]
        for original in kb:
            rule = rename(original)
            head = rule[0]
            if literal[0] != '~'+head[0]:
                continue
            subs = unify(literal[1:], head[1:])
            if subs is not None:
                rest = clause[1:] + rule[1:]
                resolvent = [(l[0],) + tuple(substitute(x,subs)
                             for x in l[1:]) for l in rest]
                queue.append((resolvent, path+[resolvent]))
    return False

query = ('Criminal','Robert')
print('Query:', display([query]))
print('Negated query:', display([('~Criminal','Robert')]))
if resolution(query):
    print('Contradiction obtained. Query proved!')
else:
    print('Query not proved')
