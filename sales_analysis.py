import pandas as pd

sales = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [50000, 30000, 20000]
}

df = pd.DataFrame(sales)

print(df)
print("Total Sales =", df["Sales"].sum())
print("Average Sales =", df["Sales"].mean())
print("Maximum Sales =", df["Sales"].max())
print("Minimum Sales =", df["Sales"].min())