"""Practical 23: 3x3 Tic-Tac-Toe agent using Min-Max (adversarial search). Agent = X (MAX), opponent = O (MIN)."""

WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
nodes = 0

def winner(b):
    for a, c, d in WINS:
        if b[a] != ' ' and b[a] == b[c] == b[d]: return b[a]
    return None

def minimax(b, player):
    global nodes; nodes += 1
    w = winner(b)
    if w == 'X': return 1
    if w == 'O': return -1
    if ' ' not in b: return 0
    scores = []
    for i in range(9):
        if b[i] == ' ':
            b[i] = player
            scores.append(minimax(b, 'O' if player == 'X' else 'X'))
            b[i] = ' '
    return max(scores) if player == 'X' else min(scores)

def best_move(b, player):
    best, move = None, None
    for i in range(9):
        if b[i] == ' ':
            b[i] = player
            s = minimax(b, 'O' if player == 'X' else 'X')
            b[i] = ' '
            if best is None or (player == 'X' and s > best) or (player == 'O' and s < best):
                best, move = s, i
    return move

def show(b):
    for r in range(3): print(" " + " | ".join(b[3*r:3*r+3]));  print("---+---+---" if r < 2 else "")

# 1) agent picks the winning move
b = list("XX OO    ")
print("Position (X to move):"); show(b)
print("Best move for X: cell", best_move(b, 'X'), "(cell numbers 0-8)\n")

# 2) agent blocks
b = list("OO X     ")
print("Position (X to move, must block):"); show(b)
print("Best move for X: cell", best_move(b, 'X'), "\n")

# 3) value of empty board
nodes = 0
print("Minimax value of empty board (perfect play):", minimax([' ']*9, 'X'), "(0 = draw)")
print("Game-tree nodes evaluated:", nodes, "\n")

# 4) full game: perfect X vs perfect O
b = [' ']*9; turn = 'X'
while winner(b) is None and ' ' in b:
    b[best_move(b, turn)] = turn; turn = 'O' if turn == 'X' else 'X'
print("Self-play final board:"); show(b)
print("Result:", winner(b) or "Draw")
