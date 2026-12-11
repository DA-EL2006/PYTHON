#-----------------------------
#AUTHOR: KAYODE DAVID ODUNAYO
#----------------------------


import pandas as pd

csv = pd.read_csv("customers-1000.csv")

print(csv)

print(csv.head(10))

print(csv.tail(10))

print(csv.to_string) #Prints the CSV dataframe without truncation

