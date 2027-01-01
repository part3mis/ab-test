import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import confint_proportions_2indep, proportions_ztest

df = pd.read_csv("emails.csv")
control = df[df["segment"] == "No E-Mail"]

print(df.groupby("segment")[["visit", "conversion", "spend"]].mean().round(4))

for name in ["Mens E-Mail", "Womens E-Mail"]:
    group = df[df["segment"] == name]
    print(f"\n{name} vs No E-Mail")

    # Yes/no outcomes: compare two proportions
    for metric in ["visit", "conversion"]:
        yes = [group[metric].sum(), control[metric].sum()]
        total = [len(group), len(control)]
        p = proportions_ztest(yes, total)[1]
        low, high = confint_proportions_2indep(yes[0], total[0], yes[1], total[1])
        print(f"{metric}: lift {low:.2%} to {high:.2%} (p = {p:.2g})")

    # Dollars: compare two averages (Welch's t-test)
    result = stats.ttest_ind(group["spend"], control["spend"], equal_var=False)
    ci = result.confidence_interval()
    print(f"spend: lift ${ci.low:.2f} to ${ci.high:.2f} per customer (p = {result.pvalue:.2g})")

# Compare the two emails with each other
mens = df[df["segment"] == "Mens E-Mail"]
womens = df[df["segment"] == "Womens E-Mail"]
print("\nMens vs Womens p-values")
for metric in ["visit", "conversion", "spend"]:
    result = stats.ttest_ind(mens[metric], womens[metric], equal_var=False)
    print(metric, f"{result.pvalue:.2g}")
