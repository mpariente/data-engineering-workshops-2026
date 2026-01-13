import sys
import pandas as pd

month = int(sys.argv[1]) 

print("Hello from pipeline.py!")

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df["Month"] = month
print(df.head())

df.to_parquet(f"output_{month}.parquet", index=False)

