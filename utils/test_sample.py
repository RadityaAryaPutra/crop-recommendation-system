import pandas as pd

df = pd.read_csv("data/crop_clean.csv")

print(df.sample(5, random_state=42))