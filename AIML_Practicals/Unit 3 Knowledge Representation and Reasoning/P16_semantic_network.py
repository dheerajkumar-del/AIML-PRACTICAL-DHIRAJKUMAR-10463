"""Practical 16: Semantic Network (graph/dict) + inference with Forward Chaining."""

# Semantic network: node -> list of (relation, node)
network = {
    "Tweety":  [("is_a", "Canary")],
    "Canary":  [("is_a", "Bird"), ("colour", "Yellow")],
    "Penguin": [("is_a", "Bird"), ("can_fly", "No")],
    "Bird":    [("is_a", "Animal"), ("has", "Wings"), ("can_fly", "Yes")],
    "Animal":  [("has", "Skin"), ("can", "Breathe")],
    "Pingu":   [("is_a", "Penguin")],
}

# Facts are triples. Rules: if all premises hold, add conclusion.
facts = {(a, rel, b) for a, links in network.items() for rel, b in links}

rules = [
    # transitivity of is_a
    ([("?x", "is_a", "?y"), ("?y", "is_a", "?z")], ("?x", "is_a", "?z")),
    # property inheritance
    ([("?x", "is_a", "?y"), ("?y", "has", "?p")], ("?x", "has", "?p")),
    ([("?x", "is_a", "?y"), ("?y", "can", "?p")], ("?x", "can", "?p")),
]

def match(pattern, fact, b):
    b = dict(b)
    for p, f in zip(pattern, fact):
        if p.startswith("?"):
            if b.setdefault(p, f) != f: return None
        elif p != f: return None
    return b

def solutions(premises, facts, b={}):
    if not premises: yield b; return
    for f in facts:
        nb = match(premises[0], f, b)
        if nb is not None:
            yield from solutions(premises[1:], facts, nb)

def forward_chain(facts, rules):
    facts = set(facts); rnd = 0
    while True:
        rnd += 1; new = set()
        for premises, concl in rules:
            for b in solutions(premises, facts):
                c = tuple(b.get(t, t) for t in concl)
                if c not in facts: new.add(c)
        if not new: break
        print(f"Round {rnd}: inferred {len(new)} new facts")
        for f in sorted(new): print("   +", f)
        facts |= new
    return facts

print("Initial facts:", len(facts))
final = forward_chain(facts, rules)
print("\nTotal facts after forward chaining:", len(final))
print("\nQueries:")
for q in [("Tweety","is_a","Animal"), ("Tweety","has","Wings"), ("Pingu","can","Breathe"), ("Pingu","has","Skin"), ("Tweety","has","Fins")]:
    print(f"  {q} ->", "TRUE" if q in final else "not derivable")
