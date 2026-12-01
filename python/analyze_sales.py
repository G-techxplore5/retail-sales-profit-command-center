import pandas as pd

df = pd.read_csv("../data_clean/sales_orders_clean.csv")

print("Rows and columns:", df.shape)
print("\nTotal Net Sales by Region:")
print(df.groupby("Region")["Net_Sales"].sum().sort_values(ascending=False))

category_summary = df.groupby("Category", as_index=False)["Net_Sales"].sum()
category_summary.to_csv("category_summary_python.csv", index=False)
print("\nSaved category_summary_python.csv")