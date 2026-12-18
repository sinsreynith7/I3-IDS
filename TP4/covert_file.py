import pandas as pd

df = pd.read_parquet("yellow_tripdata_2022-07.parquet")
df.sample(5000, random_state=42).to_csv("tripdata.csv", index=False)
print("Done!")