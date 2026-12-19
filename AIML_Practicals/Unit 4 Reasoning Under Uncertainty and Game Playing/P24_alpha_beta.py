"""Practical 24: Alpha-Beta Pruning vs plain Min-Max on a game tree (also on Tic-Tac-Toe)."""
import math

# ---------- Part A: given game tree (depth 3, branching 2): leaves left-to-right ----------
leaves = [3, 5, 6, 9, 1, 2, 0, -1]
cnt = {"minimax": 0, "alphabeta": 0}

def minimax(depth, idx, is_max):
    if depth == 3:
        cnt["minimax"] += 1; return leaves[idx]
    l = minimax(depth+1, idx*2, not is_max); r = minimax(depth+1, idx*2+1, not is_max)
    return max(l, r) if is_max else min(l, r)

def alphabeta(depth, idx, is_max, alpha, beta):
    if depth == 3:
        cnt["alphabeta"] += 1; return leaves[idx]
    if is_max:
        v = -math.inf
        for c in (idx*2, idx*2+1):
            v = max(v, alphabeta(depth+1, c, False, alpha, beta)); alpha = max(alpha, v)
            if alpha >= beta: print(f"   prune at depth {depth} (alpha={alpha}, beta={beta})"); break
        return v
    v = math.inf
    for c in (idx*2, idx*2+1):
        v = min(v, alphabeta(depth+1, c, True, alpha, beta)); beta = min(beta, v)
        if alpha >= beta: print(f"   prune at depth {depth} (alpha={alpha}, beta={beta})"); break
    return v

print("Leaf values:", leaves)
mm = minimax(0, 0, True)
print("Min-Max value:", mm, "| leaves evaluated:", cnt["minimax"])
print("Alpha-Beta run:")
ab = alphabeta(0, 0, True, -math.inf, math.inf)
print("Alpha-Beta value:", ab, "| leaves evaluated:", cnt["alphabeta"])
assert mm == ab

# ---------- Part B: efficiency on Tic-Tac-Toe ----------
WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def win(b):
    for a,c,d in WINS:
        if b[a] != ' ' and b[a] == b[c] == b[d]: return b[a]
n = {"mm": 0, "ab": 0}
def mm_ttt(b, p):
    n["mm"] += 1
    w = win(b)
    if w: return 1 if w == 'X' else -1
    if ' ' not in b: return 0
    vals = []
    for i in range(9):
        if b[i] == ' ':
            b[i] = p; vals.append(mm_ttt(b, 'O' if p == 'X' else 'X')); b[i] = ' '
    return max(vals) if p == 'X' else min(vals)
def ab_ttt(b, p, a, bt):
    n["ab"] += 1
    w = win(b)
    if w: return 1 if w == 'X' else -1
    if ' ' not in b: return 0
    v = -math.inf if p == 'X' else math.inf
    for i in range(9):
        if b[i] == ' ':
            b[i] = p; s = ab_ttt(b, 'O' if p == 'X' else 'X', a, bt); b[i] = ' '
            if p == 'X': v = max(v, s); a = max(a, v)
            else:        v = min(v, s); bt = min(bt, v)
            if a >= bt: break
    return v
r1 = mm_ttt([' ']*9, 'X'); r2 = ab_ttt([' ']*9, 'X', -math.inf, math.inf)
print(f"\nTic-Tac-Toe (empty board): Min-Max value={r1}, nodes={n['mm']}")
print(f"                           Alpha-Beta value={r2}, nodes={n['ab']}")
print(f"Nodes saved by pruning: {n['mm']-n['ab']}  ({100*(n['mm']-n['ab'])/n['mm']:.1f}% fewer)")
