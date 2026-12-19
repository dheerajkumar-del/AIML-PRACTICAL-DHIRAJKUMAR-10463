"""Practical 22: Probabilistic (Naive Bayes) weather prediction from humidity and temperature observations."""
from collections import Counter

# (temperature, humidity, outcome)
data = [
 ("hot","high","rain"),   ("hot","high","rain"),  ("hot","low","sunny"),  ("mild","high","rain"),
 ("mild","low","sunny"),  ("mild","high","cloudy"),("cool","low","sunny"), ("cool","high","cloudy"),
 ("cool","low","cloudy"), ("hot","low","sunny"),  ("mild","low","sunny"),  ("cool","high","rain"),
 ("mild","high","rain"),  ("hot","high","cloudy"),
]

classes = Counter(d[2] for d in data)
total = len(data)
print("Training samples:", total)
print("Prior P(weather):", {c: round(n/total, 3) for c, n in classes.items()})

def likelihood(feature_idx, value, cls, alpha=1):
    n_cls = classes[cls]
    count = sum(1 for d in data if d[2] == cls and d[feature_idx] == value)
    n_values = len({d[feature_idx] for d in data})
    return (count + alpha) / (n_cls + alpha * n_values)              # Laplace smoothing

def predict(temp, hum):
    scores = {}
    for c in classes:
        scores[c] = classes[c]/total * likelihood(0, temp, c) * likelihood(1, hum, c)
    z = sum(scores.values())
    return {c: s/z for c, s in scores.items()}

for temp, hum in [("hot","high"), ("mild","low"), ("cool","high"), ("cool","low")]:
    post = predict(temp, hum)
    best = max(post, key=post.get)
    print(f"\nObservation: temperature={temp}, humidity={hum}")
    for c, p in sorted(post.items(), key=lambda x: -x[1]):
        print(f"   P({c:6s} | obs) = {p:.3f}")
    print(f"   => Predicted weather: {best.upper()}")
