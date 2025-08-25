# -*- coding: utf-8 -*-
"""
Value Inc Sales Data Cleaning & Transformation Script
-----------------------------------------------------
Author: Kipp Joseph
Date: Aug 25, 2025

Description:
This script cleans and transforms raw sales transaction data for Value Inc.
Tasks performed include:
- Calculating cost, sales, profit, and markup per transaction
- Creating a consolidated date field
- Splitting and cleaning client keywords into structured columns
- Standardizing text formatting
- Merging external seasonality data
- Dropping unnecessary columns
- Exporting the cleaned dataset for further analysis and visualization
"""

import pandas as pd


# 1. Load Data

# Use semicolon (;) as separator since the file is CSV with ; delimiter
data = pd.read_csv("transaction2.csv", sep=";")

# View basic summary of the dataset
print("Initial Data Info:")
print(data.info())


# 2. Feature Engineering: Cost, Sales, Profit, Markup



# Cost per transaction
data["CostPerTransaction"] = data["CostPerItem"] * data["NumberOfItemsPurchased"]

# Sales per transaction
data["SalesPerTransaction"] = data["SellingPricePerItem"] * data["NumberOfItemsPurchased"]

# Profit per transaction
data["ProfitPerTransaction"] = data["SalesPerTransaction"] - data["CostPerTransaction"]

# Markup percentage
data["Markup"] = round(
    (data["SalesPerTransaction"] - data["CostPerTransaction"]) / data["CostPerTransaction"], 2
)


# 3. Date Field Construction



# Convert Day and Year from int → str to concatenate
day = data["Day"].astype(str)
year = data["Year"].astype(str)

# Combine into a single date string (e.g., "12-January-2023")
data["Date"] = day + "-" + data["Month"] + "-" + year






# 4. Splitting & Cleaning Client Keywords


# Split "ClientKeywords" into multiple columns
split_col = data["ClientKeywords"].str.split(",", expand=True)
data["ClientAge"] = split_col[0].str.replace("[", "", regex=False)
data["ClientType"] = split_col[1]
data["LengthOfContract"] = split_col[2].str.replace("]", "", regex=False)


# 5. Text Standardization

# Convert all item descriptions to lowercase
data["ItemDescription"] = data["ItemDescription"].str.lower()





# 6. Merge with Season Data

seasons = pd.read_csv("value_inc_seasons.csv", sep=";")
data = pd.merge(data, seasons, on="Month")





# 7. Drop Unnecessary Columns

# Drop redundant columns (keywords, raw date parts)
cols_to_drop = ["ClientKeywords", "Day", "Year", "Month"]
data.drop(columns=cols_to_drop, inplace=True)







# 8. Export Cleaned Data

data.to_csv("ValueInc_Cleaned.csv", index=False)

print("Data cleaning complete. File saved as 'ValueInc_Cleaned.csv'")












