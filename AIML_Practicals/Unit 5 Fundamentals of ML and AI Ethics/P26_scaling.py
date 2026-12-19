"""Practical 26: Min-Max Scaling and Standardization (manual formulas + scikit-learn)."""
import numpy as np, pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({
    "Age":    [22, 25, 30, 35, 40, 45, 60],
    "Salary": [25000, 32000, 45000, 52000, 61000, 75000, 120000],
    "Marks":  [55, 62, 70, 78, 85, 90, 98],
})
print("Original data:\n", df, "\n")

# Min-Max: x' = (x - min) / (max - min)
mm_manual = (df - df.min()) / (df.max() - df.min())
# Standardization: z = (x - mean) / std
zs_manual = (df - df.mean()) / df.std(ddof=0)

mm_sk = pd.DataFrame(MinMaxScaler().fit_transform(df), columns=df.columns)
zs_sk = pd.DataFrame(StandardScaler().fit_transform(df), columns=df.columns)

print("Min-Max scaled (range 0 to 1):\n", mm_manual.round(4), "\n")
print("Standardized (mean 0, std 1):\n", zs_manual.round(4), "\n")
print("Manual == scikit-learn (Min-Max)    :", np.allclose(mm_manual, mm_sk))
print("Manual == scikit-learn (Standardise):", np.allclose(zs_manual, zs_sk), "\n")
print("Min-Max   -> min:", mm_sk.min().round(2).tolist(), " max:", mm_sk.max().round(2).tolist())
print("Standard. -> mean:", zs_sk.mean().round(2).tolist(), " std:", zs_sk.std(ddof=0).round(2).tolist())
