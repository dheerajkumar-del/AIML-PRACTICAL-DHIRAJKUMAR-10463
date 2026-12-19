"""Practical 20: Bayesian Network - Burglary / Earthquake / Alarm / JohnCalls / MaryCalls (probability tables, inference by enumeration)."""
from itertools import product

P_B = {True: 0.001, False: 0.999}
P_E = {True: 0.002, False: 0.998}
P_A_given = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}  # P(A=T | B,E)
P_J_given = {True: 0.90, False: 0.05}   # P(J=T | A)
P_M_given = {True: 0.70, False: 0.01}   # P(M=T | A)

def joint(b, e, a, j, m):
    pa = P_A_given[(b, e)] if a else 1 - P_A_given[(b, e)]
    pj = P_J_given[a] if j else 1 - P_J_given[a]
    pm = P_M_given[a] if m else 1 - P_M_given[a]
    return P_B[b] * P_E[e] * pa * pj * pm

def query(target, evidence):
    """P(target=True | evidence) by enumerating the full joint distribution."""
    names = ["B", "E", "A", "J", "M"]
    num = den = 0.0
    for vals in product([True, False], repeat=5):
        w = dict(zip(names, vals))
        if any(w[k] != v for k, v in evidence.items()): continue
        p = joint(*vals)
        den += p
        if w[target]: num += p
    return num / den

print("Joint probabilities:")
print(f"  P(J,M,A,~B,~E) = {joint(False,False,True,True,True):.8f}")
print(f"  P(J,M,A, B, E) = {joint(True,True,True,True,True):.8f}")
print(f"  Sum of all 32 joint entries = {sum(joint(*v) for v in product([True,False],repeat=5)):.6f}")
print("\nMarginals / posteriors:")
print(f"  P(Burglary)                     = {query('B', {}):.6f}")
print(f"  P(Alarm)                        = {query('A', {}):.6f}")
print(f"  P(Burglary | JohnCalls)         = {query('B', {'J': True}):.6f}")
print(f"  P(Burglary | John & Mary call)  = {query('B', {'J': True, 'M': True}):.6f}")
print(f"  P(Alarm    | John & Mary call)  = {query('A', {'J': True, 'M': True}):.6f}")
print(f"  P(Earthquake | Alarm)           = {query('E', {'A': True}):.6f}")
print(f"  P(Burglary | Alarm, Earthquake) = {query('B', {'A': True, 'E': True}):.6f}   (explaining away)")
