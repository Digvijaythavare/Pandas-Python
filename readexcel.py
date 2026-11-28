import pandas as pd

df = pd.read_excel("List.xlsx")

df.to_csv("List.csv", index=False)

print(df)