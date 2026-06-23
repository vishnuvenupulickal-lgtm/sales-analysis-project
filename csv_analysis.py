import pandas as pd

df = pd.read_csv("sales.csv")

print(df)
print("Total Sales =", df["Sales"].sum())
print("Average Sales =", df["Sales"].mean())
print("Maximum Sales =", df["Sales"].max())
print("Minimum Sales =", df["Sales"].min())