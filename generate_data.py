"""Create a year of SAMPLE (made-up) expenses, with a few messy rows to clean."""
import csv, random
from datetime import date, timedelta

random.seed(42)
# category: (min amount, max amount, chance per day)
CATS = {"Food": (60, 400, .8), "Travel": (20, 250, .5), "Shopping": (200, 2500, .1),
        "Bills": (200, 900, .08), "Entertainment": (100, 600, .12), "Education": (150, 1500, .05)}

rows, day = [], date(2025, 1, 1)
while day.year == 2025:
    for cat, (low, high, chance) in CATS.items():
        if random.random() < chance:
            rows.append([day.isoformat(), cat, random.randint(low, high),
                         random.choice(["UPI", "Cash", "Card"])])
    day += timedelta(days=1)

# Add the kinds of mistakes real data has
for i in random.sample(range(len(rows)), 30):
    rows[i][1] = f"  {rows[i][1].lower()} "
for i in random.sample(range(len(rows)), 15):
    rows[i][2] = ""
rows += random.sample(rows, 20)  # duplicates

with open("expenses.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date", "category", "amount", "payment_method"])
    w.writerows(rows)
