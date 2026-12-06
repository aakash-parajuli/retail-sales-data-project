import pandas as pd
# Read Excel file
df = pd.read_excel("data/raw/raw_retail_data.xlsx")

# Save as CSV
df.to_csv("data/raw/retail_sales_data_raw.csv", index=False)

print("Excel successfully converted to CSV!")