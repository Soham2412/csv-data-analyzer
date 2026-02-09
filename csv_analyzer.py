import pandas as pd
# Load the CSV file into the DataFrame in my case i have created a csv file named data.csv and added some data to it using the code in data.py
df = pd.read_csv("data.csv") 
 
print("First 5 rows:")
print(df.head())

print("\nSummary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
