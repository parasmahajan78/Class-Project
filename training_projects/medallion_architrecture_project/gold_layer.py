import pandas as pd

# Load Silver data
gold_df = pd.read_csv('data/silver/sales_cleaned.csv')

# Convert date column
gold_df['order_date'] = pd.to_datetime(gold_df['order_date'])

# Create month column
gold_df['month'] = gold_df['order_date'].dt.to_period('M')

# -----------------------------
# Product Summary
# -----------------------------
product_summary = (
    gold_df
    .groupby('product')
    .agg(
        total_quantity=('quantity', 'sum'),
        total_sales=('total_amount', 'sum')
    )
    .reset_index()
)
# Save product summary
product_summary.to_csv('data/gold/product_summary.csv', index=False)

# -----------------------------
# Region Summary
# -----------------------------
region_summary = (
    gold_df
    .groupby('region')
    .agg(
        total_orders=('order_id', 'count'),
        total_sales=('total_amount', 'sum')
    )
    .reset_index()
)

# Save region summary
region_summary.to_csv('data/gold/region_summary.csv', index=False)

# -----------------------------
# Monthly Summary
# -----------------------------
monthly_summary = (
    gold_df
    .groupby('month')
    .agg(
        total_sales=('total_amount', 'sum')
    )
    .reset_index()
)

# Save monthly summary
monthly_summary.to_csv('data/gold/monthly_summary.csv', index=False)

print('\nProduct Summary')
print(product_summary)

print('\nRegion Summary')
print(region_summary)

print('\nMonthly Summary')
print(monthly_summary)