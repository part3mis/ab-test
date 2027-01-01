import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("emails.csv")

# Who is in each row of the chart
customers = {
    "Everyone": df,
    "Bought men's only": df[(df["mens"] == 1) & (df["womens"] == 0)],
    "Bought women's only": df[(df["mens"] == 0) & (df["womens"] == 1)],
    "Bought both": df[(df["mens"] == 1) & (df["womens"] == 1)],
}
# column: (title, multiplier so rates show as percentage points)
metrics = {
    "visit": ("Visits (points)", 100),
    "conversion": ("Purchases (points)", 100),
    "spend": ("Spend ($ per customer)", 1),
}

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)

for ax, (metric, (title, scale)) in zip(axes, metrics.items()):
    for email, label, offset in [("Mens E-Mail", "Men's email", -0.15),
                                 ("Womens E-Mail", "Women's email", 0.15)]:
        lifts, errors = [], []
        for people in customers.values():
            group = people[people["segment"] == email][metric]
            control = people[people["segment"] == "No E-Mail"][metric]
            lifts.append((group.mean() - control.mean()) * scale)
            # half-width of an approximate 95% confidence interval
            errors.append(1.96 * np.sqrt(group.var() / len(group)
                                         + control.var() / len(control)) * scale)
        positions = np.arange(len(customers)) + offset
        ax.errorbar(lifts, positions, xerr=errors, fmt="o", capsize=3, label=label)
    ax.axvline(0, color="gray", linestyle="--")  # zero means no effect
    ax.set_title(title)

axes[0].set_yticks(range(len(customers)), list(customers))
axes[0].invert_yaxis()
axes[2].legend()
fig.suptitle("Lift compared with no email (95% confidence intervals)")
fig.tight_layout()
fig.savefig("lift.png", dpi=150)
print("Saved lift.png")
