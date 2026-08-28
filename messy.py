import pandas as pd

data = pd.read_csv("messy.csv")

print("Before cleaning:")
print(data)

print("\nMissing values:")
print(data.isnull().sum())

data["age"] = data["age"].fillna(0)
data = data.dropna()

data["name"] = data["name"].str.strip()
data["city"] = data["city"].str.strip()

print("\nAfter cleaning:")
print(data)