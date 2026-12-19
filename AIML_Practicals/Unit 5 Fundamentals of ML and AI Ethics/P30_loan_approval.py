"""Practical 30: Loan Approval - k-NN (distance-based) and rule-based classifiers, evaluated with precision, recall, F1."""
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix, accuracy_score

rng = np.random.default_rng(11)
n = 200
income  = rng.normal(50, 20, n).clip(10, 150)          # in thousands
credit  = rng.normal(650, 80, n).clip(300, 850)
debt_r  = rng.uniform(0.05, 0.7, n)                    # debt-to-income
score = 0.03*income + 0.01*(credit-600) - 4*debt_r + rng.normal(0, 0.8, n)
approved = (score > 1.2).astype(int)
df = pd.DataFrame({"income": income, "credit": credit, "debt_ratio": debt_r, "approved": approved})
print("Dataset:", df.shape, "| approval rate:", f"{approved.mean():.1%}")

X = df[["income", "credit", "debt_ratio"]].values; y = df.approved.values
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=3, stratify=y)

# ---- rule-based ----
def rule(r): return int(r[1] >= 650 and r[2] <= 0.45 and r[0] >= 35)
pred_rule = np.array([rule(r) for r in Xte])

# ---- distance-based: k-NN with min-max scaling (written from scratch) ----
lo, hi = Xtr.min(0), Xtr.max(0)
sc = lambda M: (M - lo) / (hi - lo)
def knn(sample, k=5):
    d = np.linalg.norm(sc(Xtr) - sc(sample), axis=1)
    return int(ytr[np.argsort(d)[:k]].mean() >= 0.5)
pred_knn = np.array([knn(r) for r in Xte])

def report(name, pred):
    tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
    print(f"\n{name}\n  Confusion: TP={tp} FP={fp} FN={fn} TN={tn}")
    print(f"  Accuracy ={accuracy_score(yte, pred):.3f}")
    print(f"  Precision={precision_score(yte, pred):.3f}  (TP/(TP+FP))")
    print(f"  Recall   ={recall_score(yte, pred):.3f}  (TP/(TP+FN))")
    print(f"  F1-score ={f1_score(yte, pred):.3f}")
report("Rule-based classifier", pred_rule)
report("Distance-based classifier (k-NN, k=5)", pred_knn)

print("\nNew applicants:")
for inc, cr, dr in [(80, 750, 0.20), (30, 580, 0.60), (55, 660, 0.40)]:
    s = np.array([inc, cr, dr])
    print(f"  income={inc}k credit={cr} debt_ratio={dr}: rule -> {'Approve' if rule(s) else 'Reject'}, kNN -> {'Approve' if knn(s) else 'Reject'}")
