import pandas as pd
data = pd.read_csv("data.csv")
print(data) 
print(data.head(3)) # first 3 rows
print(data.shape) # (rows, columns)
print(data.columns.tolist()) # list of column names
print(data["score"]) # every score
print(data["city"]) # every city
print("How many people:", len(data))
print("Average score:", data["score"].mean())
print("Highest score:", data["score"].max())
print("Lowest score:", data["score"].min())
top = data["score"].idxmax() # position of the highest score
print("Top scorer:", data.loc[top, "name"])
high = data[data["score"] > 80]
print(high)
print("How many scored above 80:", len(high))
print(data.groupby("city")["score"].mean())