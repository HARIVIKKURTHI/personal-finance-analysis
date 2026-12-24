"""Clean the data, run the SQL queries and draw charts."""
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("expenses.csv")
raw = len(df)

# Cleaning (each row is one day's total per category, so repeats are errors)
df["category"] = df["category"].str.strip().str.title()
df = df.drop_duplicates()
df = df.dropna(subset=["amount"])
print(f"Rows: {raw} raw, {len(df)} after cleaning")

db = sqlite3.connect(":memory:")
df.to_sql("expenses", db, index=False)

results = {}
for block in open("queries.sql").read().split("-- name: ")[1:]:
    name, query = block.split("\n", 1)
    results[name] = pd.read_sql(query, db)
    print(f"\n{name}\n{results[name].to_string(index=False)}")

fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5))
m, c = results["monthly_spend"], results["category_share"]
a.plot(m["month"].str[5:], m["total"], marker="o")
a.set(title="Monthly spending (sample data)", xlabel="Month of 2025", ylabel="Rupees")
a.set_ylim(bottom=0)
b.barh(c["category"], c["total"])
b.invert_yaxis()
b.set(title="Spending by category", xlabel="Rupees")
plt.tight_layout()
plt.savefig("dashboard.png", dpi=120)
