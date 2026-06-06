import pandas as pd

# Read raw data
bronze_df = pd.read_csv('data/bronze/sales_raw.csv')

print('Bronze Layer Data')
print(bronze_df.head())

print('\nDataset Info')
print(bronze_df.info())

print('\nMissing Values')
print(bronze_df.isnull().sum())