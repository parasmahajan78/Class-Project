import pandas as pd

# Load Bronze data
silver_df = pd.read_csv('data/bronze/sales_raw.csv')

# Remove duplicate rows
silver_df = silver_df.drop_duplicates()

# Convert order_date to datetime
silver_df['order_date'] = pd.to_datetime(silver_df['order_date'])

# Create total_amount column
silver_df['total_amount'] = silver_df['quantity'] * silver_df['price']

# Standardize text columns
silver_df['product'] = silver_df['product'].str.title()
silver_df['region'] = silver_df['region'].str.title()

# Save cleaned data
silver_df.to_csv('data/silver/sales_cleaned.csv', index=False)

print('Silver Layer Created Successfully')
print(silver_df.head())