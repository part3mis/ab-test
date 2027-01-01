import pandas as pd

df = pd.read_csv("emails.csv")

# 1. What does the data look like?
print(df.shape)
print(df.head())
print("Missing values:", df.isna().sum().sum())

# 2. Are the three groups about the same size?
print(df["segment"].value_counts())

# 3. Were the customers similar BEFORE any email was sent?
before = ["recency", "history", "mens", "womens", "newbie"]
print(df.groupby("segment")[before].mean().T.round(3))
