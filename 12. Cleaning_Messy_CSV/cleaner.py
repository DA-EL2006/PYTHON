import pandas as pd

df = pd.read_csv("b2b_invoices.csv")

print(df)

print(df.isna().sum()) #Prints the number of missing values in each column