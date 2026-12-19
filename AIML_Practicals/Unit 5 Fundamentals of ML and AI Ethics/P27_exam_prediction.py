"""Practical 27: Student Exam Performance Prediction from attendance and internal marks (rule-based + Decision Tree)."""
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rows = [  # attendance %, internal marks /50, result
 (95,45,"Pass"),(90,40,"Pass"),(85,38,"Pass"),(80,35,"Pass"),(78,30,"Pass"),(92,28,"Pass"),(70,32,"Pass"),(88,22,"Pass"),
 (60,20,"Fail"),(55,25,"Fail"),(65,15,"Fail"),(50,18,"Fail"),(72,12,"Fail"),(45,30,"Fail"),(68,14,"Fail"),(58,10,"Fail"),
 (82,26,"Pass"),(74,27,"Pass"),(62,33,"Fail"),(40,12,"Fail"),(97,48,"Pass"),(66,29,"Fail"),(77,24,"Pass"),(52,38,"Fail"),
]
df = pd.DataFrame(rows, columns=["Attendance", "Internal", "Result"])

def rule_based(att, internal):
    if att >= 75 and internal >= 20: return "Pass"
    if att >= 65 and internal >= 30: return "Pass"
    return "Fail"

df["RulePred"] = [rule_based(a, i) for a, i in zip(df.Attendance, df.Internal)]
print("Rule-based accuracy on all data:", f"{accuracy_score(df.Result, df.RulePred):.2%}")

X, y = df[["Attendance", "Internal"]], df.Result
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=1, stratify=y)
tree = DecisionTreeClassifier(max_depth=3, random_state=1).fit(Xtr, ytr)
print("Decision tree  train accuracy:", f"{accuracy_score(ytr, tree.predict(Xtr)):.2%}", "| test accuracy:", f"{accuracy_score(yte, tree.predict(Xte)):.2%}")
print("\nLearned tree:\n" + export_text(tree, feature_names=["Attendance", "Internal"]))

print("Predictions for new students:")
for att, internal in [(90, 40), (60, 20), (78, 25), (50, 45), (70, 31)]:
    t = tree.predict(pd.DataFrame([[att, internal]], columns=X.columns))[0]
    print(f"  attendance={att}%, internal={internal}/50 -> rule: {rule_based(att, internal)}, tree: {t}")
