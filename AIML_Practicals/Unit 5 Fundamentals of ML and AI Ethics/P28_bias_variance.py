"""Practical 28: Bias-Variance tradeoff - classifier complexity (tree depth) vs train/test error."""
import numpy as np
from sklearn.datasets import make_moons
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

X, y = make_moons(n_samples=400, noise=0.35, random_state=7)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=7)

print(f"{'max_depth':>9} {'train acc':>10} {'test acc':>10} {'gap':>7}   diagnosis")
rows = []
for d in [1, 2, 3, 4, 5, 7, 10, 15, None]:
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr)
    tr, te = m.score(Xtr, ytr), m.score(Xte, yte)
    rows.append((d, tr, te))
for d, tr, te in rows:
    diag = "high BIAS (underfit)" if tr < 0.85 and te < 0.85 else ("high VARIANCE (overfit)" if tr - te > 0.10 else "good balance")
    print(f"{str(d):>9} {tr:10.3f} {te:10.3f} {tr-te:7.3f}   {diag}")
best = max(rows, key=lambda r: r[2])
print(f"\nBest test accuracy {best[2]:.3f} at max_depth = {best[0]}")

# variance across resampled training sets
print("\nVariance check: test-accuracy spread over 20 random train/test splits")
for d in [1, 4, None]:
    accs = []
    for s in range(20):
        a, b, c, e = train_test_split(X, y, test_size=0.3, random_state=s)
        accs.append(DecisionTreeClassifier(max_depth=d, random_state=0).fit(a, c).score(b, e))
    print(f"  max_depth={str(d):>4}: mean={np.mean(accs):.3f}  std={np.std(accs):.3f}")
