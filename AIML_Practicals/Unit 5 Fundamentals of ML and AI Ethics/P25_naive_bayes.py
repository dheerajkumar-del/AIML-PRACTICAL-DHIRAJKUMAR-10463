"""Practical 25: Naive Bayes classifier on a small dataset - from scratch (NumPy-free) and verified with scikit-learn."""
from collections import Counter, defaultdict
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import OrdinalEncoder

# classic "Play Tennis" dataset: Outlook, Temperature, Humidity, Wind -> Play
data = [
 ("Sunny","Hot","High","Weak","No"),      ("Sunny","Hot","High","Strong","No"),
 ("Overcast","Hot","High","Weak","Yes"),  ("Rain","Mild","High","Weak","Yes"),
 ("Rain","Cool","Normal","Weak","Yes"),   ("Rain","Cool","Normal","Strong","No"),
 ("Overcast","Cool","Normal","Strong","Yes"), ("Sunny","Mild","High","Weak","No"),
 ("Sunny","Cool","Normal","Weak","Yes"),  ("Rain","Mild","Normal","Weak","Yes"),
 ("Sunny","Mild","Normal","Strong","Yes"),("Overcast","Mild","High","Strong","Yes"),
 ("Overcast","Hot","Normal","Weak","Yes"),("Rain","Mild","High","Strong","No"),
]
features = ["Outlook", "Temperature", "Humidity", "Wind"]
X = [d[:-1] for d in data]; y = [d[-1] for d in data]

# ---- from scratch ----
class_count = Counter(y); n = len(y)
cond = defaultdict(Counter)                   # (feature_idx, class) -> Counter(value)
vals = [set() for _ in features]
for row, c in zip(X, y):
    for i, v in enumerate(row): cond[(i, c)][v] += 1; vals[i].add(v)

def predict(sample):
    post = {}
    for c in class_count:
        p = class_count[c] / n
        for i, v in enumerate(sample):
            p *= (cond[(i, c)][v] + 1) / (class_count[c] + len(vals[i]))      # Laplace smoothing
        post[c] = p
    z = sum(post.values())
    return {c: p / z for c, p in post.items()}

print("Priors:", {c: f"{k}/{n}" for c, k in class_count.items()})
sample = ("Sunny", "Cool", "High", "Strong")
post = predict(sample)
print(f"\nNew sample {dict(zip(features, sample))}")
for c, p in post.items(): print(f"  P(Play={c} | sample) = {p:.4f}")
print("  Prediction (from scratch):", max(post, key=post.get))

# ---- scikit-learn check ----
enc = OrdinalEncoder(); Xe = enc.fit_transform(X)
model = CategoricalNB(alpha=1).fit(Xe, y)
pr = model.predict_proba(enc.transform([sample]))[0]
print("\nscikit-learn CategoricalNB:", {str(c): round(float(p),4) for c, p in zip(model.classes_, pr)}, "->", model.predict(enc.transform([sample]))[0])
acc = (model.predict(Xe) == __import__('numpy').array(y)).mean()
print(f"Training accuracy: {acc:.2%}")
