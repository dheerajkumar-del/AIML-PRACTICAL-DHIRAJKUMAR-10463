"""Practical 15: Unification + Resolution refutation in First Order Logic.

Terms: variables are lowercase strings starting with '?', e.g. '?x'.
Constants/functions are tuples or plain strings: ('Man','Socrates'), 'Socrates'.
Literal = (sign, predicate, args) ; clause = frozenset of literals.
"""
import itertools

def is_var(t): return isinstance(t, str) and t.startswith('?')

def substitute(t, s):
    if is_var(t):
        return substitute(s[t], s) if t in s else t
    if isinstance(t, tuple):
        return tuple(substitute(a, s) for a in t)
    return t

def occurs(v, t, s):
    t = substitute(t, s)
    return v == t or (isinstance(t, tuple) and any(occurs(v, a, s) for a in t))

def unify(x, y, s):
    if s is None: return None
    x, y = substitute(x, s), substitute(y, s)
    if x == y: return s
    if is_var(x):
        return None if occurs(x, y, s) else {**s, x: y}
    if is_var(y):
        return None if occurs(y, x, s) else {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            s = unify(a, b, s)
            if s is None: return None
        return s
    return None

counter = itertools.count()
def rename(clause):
    n = next(counter); m = {}
    def r(t):
        if is_var(t): return m.setdefault(t, f"{t}_{n}")
        if isinstance(t, tuple): return tuple(r(a) for a in t)
        return t
    return frozenset((sg, p, tuple(r(a) for a in args)) for sg, p, args in clause)

def resolve(c1, c2):
    out = []
    c1, c2 = rename(c1), rename(c2)
    for l1 in c1:
        for l2 in c2:
            if l1[1] == l2[1] and l1[0] != l2[0]:
                s = unify(l1[2], l2[2], {})
                if s is not None:
                    new = (c1 - {l1}) | (c2 - {l2})
                    new = frozenset((sg, p, tuple(substitute(a, s) for a in args)) for sg, p, args in new)
                    out.append((new, s))
    return out

def fmt(c):
    if not c: return "[] (EMPTY CLAUSE)"
    def lit(l): return ("~" if l[0] == '-' else "") + l[1] + "(" + ",".join(map(str, l[2])) + ")"
    return " v ".join(sorted(lit(l) for l in c))

def refute(kb, show=True):
    clauses = list(kb); known = set(clauses); step = 0
    while True:
        new = []
        for a, b in itertools.combinations(clauses, 2):
            for res, s in resolve(a, b):
                if len(res) > 6: continue
                step += 1
                if show: print(f"  Step {step}: resolve [{fmt(a)}] & [{fmt(b)}]  =>  {fmt(res)}")
                if not res:
                    return True
                if res not in known:
                    known.add(res); new.append(res)
        if not new: return False
        clauses += new
        if step > 400: return False

# ---- Theorem: Socrates is mortal ----
# 1. All men are mortal : forall x Man(x) -> Mortal(x)  ==  ~Man(x) v Mortal(x)
# 2. Socrates is a man  : Man(Socrates)
# Negated goal          : ~Mortal(Socrates)
print("Unification demo:")
print("  unify Knows(John,?x) with Knows(?y,Mary):", unify(("Knows","John","?x"), ("Knows","?y","Mary"), {}))
print("  unify P(?x,f(?x)) with P(a,?y)          :", unify(("P","?x",("f","?x")), ("P","a","?y"), {}))
print("  unify P(?x,?x) with P(a,b)              :", unify(("P","?x","?x"), ("P","a","b"), {}))

print("\nTheorem: All men are mortal; Socrates is a man  |=  Socrates is mortal")
kb = [
    frozenset({('-', 'Man',    ('?x',)), ('+', 'Mortal', ('?x',))}),
    frozenset({('+', 'Man',    ('Socrates',))}),
    frozenset({('-', 'Mortal', ('Socrates',))}),          # negated goal
]
print("Clauses in CNF:"); [print("  ", fmt(c)) for c in kb]
print("Resolution proof:")
print("THEOREM PROVED (contradiction reached)" if refute(kb) else "Could not prove")

print("\nTheorem 2: Every student is clever; clever people pass; Ravi is a student |= Ravi passes")
kb2 = [
    frozenset({('-','Student',('?x',)), ('+','Clever',('?x',))}),
    frozenset({('-','Clever',('?y',)),  ('+','Passes',('?y',))}),
    frozenset({('+','Student',('Ravi',))}),
    frozenset({('-','Passes',('Ravi',))}),
]
print("Resolution proof:")
print("THEOREM PROVED (contradiction reached)" if refute(kb2) else "Could not prove")
