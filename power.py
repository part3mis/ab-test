import numpy as np
import pandas as pd
from scipy.stats import norm

df = pd.read_csv("emails.csv")
control = df[df["segment"] == "No E-Mail"]
n = len(control)  # each group is about this size

alpha = 0.05 / 6  # the same strict cutoff as before (six tests)
power = 0.80      # chance of detecting a real effect of this size
z = norm.ppf(1 - alpha / 2) + norm.ppf(power)

print(f"Smallest lift detectable with about {n:,} customers per group:")
for metric in ["visit", "conversion", "spend"]:
    smallest = z * np.sqrt(2 * control[metric].var() / n)
    if metric == "spend":
        print(f"  {metric}: ${smallest:.2f} per customer")
    else:
        print(f"  {metric}: {smallest * 100:.2f} percentage points")
