"""Practical 21: Uncertain reasoning with confidence factors (MYCIN-style certainty factors)."""

def cf_and(*cfs):   return min(cfs)                      # conjunction of premises
def cf_or(*cfs):    return max(cfs)
def cf_combine(a, b):
    """Combine two CFs supporting the same conclusion."""
    if a >= 0 and b >= 0: return a + b * (1 - a)
    if a <= 0 and b <= 0: return a + b * (1 + a)
    return (a + b) / (1 - min(abs(a), abs(b)))

# evidence with confidence (0..1)
evidence = {"fever": 0.9, "cough": 0.8, "headache": 0.6, "sore_throat": 0.5, "rash": 0.7}

# (premises, conclusion, rule certainty)
rules = [
    (["fever", "cough"],        "flu",       0.7),
    (["fever", "headache"],     "flu",       0.5),
    (["cough", "sore_throat"],  "cold",      0.6),
    (["fever", "rash"],         "measles",   0.8),
    (["sore_throat"],           "cold",      0.4),
]

print("Evidence:", evidence, "\n")
beliefs = {}
for prem, concl, rule_cf in rules:
    premise_cf = cf_and(*[evidence.get(p, 0) for p in prem])
    contribution = premise_cf * rule_cf
    print(f"IF {' AND '.join(prem):22s} THEN {concl:8s}  premise CF={premise_cf:.2f} x rule CF={rule_cf:.2f} = {contribution:.3f}")
    beliefs.setdefault(concl, []).append(contribution)

print("\nCombined confidence for each hypothesis:")
final = {}
for h, cs in beliefs.items():
    cf = cs[0]
    for c in cs[1:]: cf = cf_combine(cf, c)
    final[h] = cf
for h, cf in sorted(final.items(), key=lambda x: -x[1]):
    print(f"  {h:8s} -> CF = {cf:.3f}")
best = max(final, key=final.get)
print(f"\nMost likely conclusion: {best} (confidence {final[best]:.1%})")
