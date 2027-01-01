"""Exploratory: does the better email depend on what a customer bought before?"""
import numpy as np
import pandas as pd

df = pd.read_csv("emails.csv")

# Put each customer in one group based on past purchases
df["bought"] = np.select(
    [(df["mens"] == 1) & (df["womens"] == 1), df["mens"] == 1],
    ["both", "mens only"],
    default="womens only",
)


def lift(group, control, metric):
    """Difference in averages with an approximate 95% confidence interval."""
    diff = group[metric].mean() - control[metric].mean()
    error = 1.96 * np.sqrt(group[metric].var() / len(group) + control[metric].var() / len(control))
    return diff, diff - error, diff + error


for bought, people in df.groupby("bought"):
    print(f"\nPast purchases: {bought} ({len(people):,} customers)")
    control = people[people["segment"] == "No E-Mail"]
    for email in ["Mens E-Mail", "Womens E-Mail"]:
        group = people[people["segment"] == email]
        for metric in ["visit", "conversion", "spend"]:
            diff, low, high = lift(group, control, metric)
            print(f"  {email:14} {metric:10} {diff:.4f}  ({low:.4f} to {high:.4f})")
