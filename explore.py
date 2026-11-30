# Reflection
# 1. A Boolean filter checks a condition for each row and keeps only the
# rows where the condition is True. For example, region == "South" keeps
# only the sales records from the South region.
#
# 2. df["revenue"] returns a Series (one-dimensional). df[["revenue"]]
# returns a DataFrame (two-dimensional) with one column. The distinction
# matters when an operation expects a Series or a DataFrame.
#
# 3. Pandas makes data analysis repeatable and efficient. It can load,
# filter, sort, and export thousands of records with a script, and the
# same steps can be rerun consistently without manual spreadsheet work.

import pandas as pd

# Exercise 1: Load it
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Filter by region
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3: Top 5 by revenue
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

# Exercise 4: Two-condition filter
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5: A new column
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# Exercise 6: Unique values
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7: Select columns
region_product_revenue = df[["region", "product", "revenue"]]
print(region_product_revenue.shape)

# Exercise 8: Save
df.to_csv("data/explored.csv", index=False)
from pathlib import Path
print(Path("data/explored.csv").exists())
