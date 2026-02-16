import pandas as pd
import matplotlib.pyplot as plt

# Vytvoření jednoduchých dat
data = {
    "Category": ["Food", "Rent", "Transport", "Food", "Entertainment", "Food", "Transport"],
    "Amount": [250, 1200, 80, 150, 200, 300, 60]
}

df = pd.DataFrame(data)

# Součet podle kategorií
summary = df.groupby("Category")["Amount"].sum()

print("Expense Summary:")
print(summary)

# Graf
summary.plot(kind="bar")
plt.title("Expenses by Category")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("expenses_chart.png")
print("Chart saved as expenses_chart.png")

