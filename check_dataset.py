import pandas as pd

df = pd.read_csv("data/final_microgrid_dataset.csv")

print(df.head())
print(df.columns)
print(df.shape)