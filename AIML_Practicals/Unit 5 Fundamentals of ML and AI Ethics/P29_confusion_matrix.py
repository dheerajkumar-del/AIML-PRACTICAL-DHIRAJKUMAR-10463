"""Practical 29: Accuracy of a classifier from a confusion matrix (TP, TN, FP, FN)."""
import numpy as np

actual    = [1,0,1,1,0,1,0,0,1,0,1,1,0,0,1,0,1,0,0,1]
predicted = [1,0,1,0,0,1,1,0,1,0,1,1,0,1,1,0,0,0,0,1]

a, p = np.array(actual), np.array(predicted)
TP = int(((a == 1) & (p == 1)).sum())
TN = int(((a == 0) & (p == 0)).sum())
FP = int(((a == 0) & (p == 1)).sum())
FN = int(((a == 1) & (p == 0)).sum())

print("Actual   :", actual)
print("Predicted:", predicted, "\n")
print("Confusion matrix")
print("                 Pred Positive   Pred Negative")
print(f"Actual Positive  TP = {TP:<9d}  FN = {FN}")
print(f"Actual Negative  FP = {FP:<9d}  TN = {TN}\n")
acc = (TP + TN) / (TP + TN + FP + FN)
print(f"Accuracy = (TP+TN)/(TP+TN+FP+FN) = ({TP}+{TN})/{TP+TN+FP+FN} = {acc:.4f}")
print(f"Accuracy percentage = {acc*100:.2f}%")
from sklearn.metrics import accuracy_score, confusion_matrix
print("\nscikit-learn check:", f"{accuracy_score(a, p)*100:.2f}%", "| matrix [[TN,FP],[FN,TP]] =", confusion_matrix(a, p).tolist())
