# ============================================================
# SUPPLY CHAIN – LATE DELIVERY & PROFITABILITY ANALYSIS
# Python: Dataset Inspection, Cleaning, EDA, Statistics & Charts
# ============================================================


# ============================================================
# 01. IMPORT LIBRARIES
# ============================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import chi2_contingency


# ============================================================
# 02. FILE PATHS
# ============================================================

# Main project folder
project_path = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Raw dataset location
file_path = os.path.join(
    project_path,
    "data",
    "raw", 
    "DataCoSupplyChainDataset.csv"
)

# Output folders
processed_path = os.path.join(project_path, "data", "processed")
documentation_path = os.path.join(project_path, "documentation", "data_quality")

# Create folders if they do not already exist
os.makedirs(processed_path, exist_ok=True)
os.makedirs(documentation_path, exist_ok=True)


# ============================================================
# 03. LOAD DATASET
# ============================================================

# latin1 encoding is used because the original dataset
# may contain characters that cannot be read using UTF-8.

df = pd.read_csv(file_path, encoding="latin1")

print("\n===== DATASET LOADED SUCCESSFULLY =====")
print("Dataset Shape:", df.shape)


# ============================================================
# 04. INITIAL DATASET INSPECTION
# ============================================================

# Display the first five rows
print("\n===== FIRST FIVE ROWS =====")
print(df.head())

# Display all column names
print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

# Display dataset information
print("\n===== DATASET INFORMATION =====")
df.info()

# Check missing values in each column
print("\n===== MISSING VALUES =====")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Check total missing values
print("\nTotal Missing Values:", df.isnull().sum().sum())

# Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())


# ============================================================
# 05. ORDER & ORDER ITEM LEVEL ANALYSIS
# ============================================================

# Each row represents an individual order item.
# Order Id identifies the complete order.
# Order Item Id identifies an individual item within an order.

print("\n===== ORDER LEVEL ANALYSIS =====")

print("Total Order Items:", df["Order Item Id"].nunique())
print("Total Unique Orders:", df["Order Id"].nunique())
print("Total Unique Customers:", df["Customer Id"].nunique())
print("Total Unique Products:", df["Product Card Id"].nunique())

# Calculate how many items are present in each order
items_per_order = df.groupby("Order Id")["Order Item Id"].count()

print("\nAverage Items Per Order:", items_per_order.mean())
print("Maximum Items In One Order:", items_per_order.max())
print("Minimum Items In One Order:", items_per_order.min())

# Count orders containing more than one item
multi_item_orders = (items_per_order > 1).sum()

print("Orders With Multiple Items:", multi_item_orders)


# ============================================================
# 06. FINANCIAL DATA VALIDATION
# ============================================================

# Financial values are checked at order-item level.
# We should not assume that a column is order-level
# just because its name contains the word "Order".

print("\n===== FINANCIAL SUMMARY =====")

print("Total Sales:", df["Sales"].sum())
print("Total Order Item Total:", df["Order Item Total"].sum())
print("Total Profit:", df["Order Profit Per Order"].sum())
print("Total Benefit:", df["Benefit per order"].sum())

# Select Order Id 2 specifically for checking
sample_order = df[df["Order Id"] == 2]

print("\n===== ORDER ID 2 FINANCIAL SUMMARY =====")

print("Number Of Items:", len(sample_order))
print("Total Sales:", sample_order["Sales"].sum())
print("Total Order Item Total:", sample_order["Order Item Total"].sum())
print("Total Profit:", sample_order["Order Profit Per Order"].sum())
print("Total Benefit:", sample_order["Benefit per order"].sum())


#
# ============================================================
# 07. DATE CONVERSION & FEATURE ENGINEERING
# ============================================================

# Convert date columns from text to datetime format.
# This allows date-based calculations and monthly analysis.

df["order date (DateOrders)"] = pd.to_datetime(
    df["order date (DateOrders)"],
    errors="coerce"
)

df["shipping date (DateOrders)"] = pd.to_datetime(
    df["shipping date (DateOrders)"],
    errors="coerce"
)

# Check whether any dates failed to convert.
print("\n===== DATE CONVERSION CHECK =====")
print("Order Date Missing:", df["order date (DateOrders)"].isnull().sum())
print("Shipping Date Missing:", df["shipping date (DateOrders)"].isnull().sum())

# Display the overall order date range.
print("\n===== DATE RANGE =====")
print("Minimum Order Date:", df["order date (DateOrders)"].min())
print("Maximum Order Date:", df["order date (DateOrders)"].max())


# Calculate delivery delay.
# Positive = Late, Negative = Early, Zero = On schedule.

df["Delay Days"] = (
    df["Days for shipping (real)"]
    - df["Days for shipment (scheduled)"]
)

# Create a binary Late Flag.
# 1 = Late, 0 = Not late.

df["Late Flag"] = (df["Delay Days"] > 0).astype(int)

# Extract month number from the order date.
df["Order Month"] = df["order date (DateOrders)"].dt.month

# Create Year-Month for chronological monthly analysis.
# This prevents January of different years from being combined.

df["Year-Month"] = (
    df["order date (DateOrders)"].dt.to_period("M").astype(str)
)

print("\n===== NEW COLUMNS CREATED =====")
print(df[[
    "Delay Days",
    "Late Flag",
    "Order Month",
    "Year-Month"
]].head())

print("\n===== NEW COLUMN MISSING VALUES =====")
print(df[[
    "Delay Days",
    "Late Flag",
    "Order Month",
    "Year-Month"
]].isnull().sum())


# ============================================================
# 08. DATA QUALITY CHECK & CLEANING
# ============================================================

# Check missing values before cleaning.

print("\n===== MISSING VALUES BEFORE CLEANING =====")

missing_before = df.isnull().sum()
print(missing_before[missing_before > 0])

# Remove columns that are not required for this analysis.
# Also remove personal customer information for privacy.

columns_to_drop = [
    "Product Description",
    "Order Zipcode",
    "Customer Email",
    "Customer Fname",
    "Customer Lname",
    "Customer Password",
    "Customer Street",
    "Customer Zipcode"
]

# Drop the selected columns.
df.drop(
    columns=columns_to_drop,
    inplace=True,
    errors="ignore"
)

print("\n===== DATASET AFTER CLEANING =====")
print("Updated Shape:", df.shape)

# Verify missing values after cleaning.
print("Missing Values After Cleaning:", df.isnull().sum().sum())

# Verify duplicate rows.
print("Duplicate Rows After Cleaning:", df.duplicated().sum())

# Display updated dataset information.
print("\n===== UPDATED DATA TYPES =====")
df.info()


# ============================================================
# 09. DELIVERY STATUS VALIDATION
# ============================================================

# Compare calculated Late Flag with the original Delivery Status.
# This helps us identify differences in delivery records.

print("\n===== DELIVERY STATUS COUNTS =====")
print(df["Delivery Status"].value_counts())

print("\n===== DELIVERY STATUS VS LATE FLAG =====")

delivery_check = pd.crosstab(
    df["Delivery Status"],
    df["Late Flag"]
)

print(delivery_check)

# Analyse cancelled items separately.
# Cancelled items should not automatically be treated
# as completed deliveries.

print("\n===== CANCELLED ORDER ANALYSIS =====")

cancelled_orders = df[
    df["Delivery Status"] == "Shipping canceled"
]

print("Total Cancelled Items:", len(cancelled_orders))

print(
    "Cancelled Items With Late Flag 1:",
    (cancelled_orders["Late Flag"] == 1).sum()
)

print(
    "Cancelled Items With Late Flag 0:",
    (cancelled_orders["Late Flag"] == 0).sum()
)

# Important:
# Late Flag is calculated using Delay Days.
# The overall delay-based late rate includes cancelled items
# where Delay Days is greater than zero.
# It is not the completed-delivery-only late rate.


# Create a separate dataset for business analysis by excluding cancelled items.
# Keep the original cleaned dataset unchanged for validation and MySQL.
analysis_df = df[
    df["Delivery Status"] != "Shipping canceled"
].copy()

print("\n===== DATASET FOR BUSINESS ANALYSIS =====")
print("Total Items:", len(analysis_df))
print("Late Items:", analysis_df["Late Flag"].sum())
print("Non-Late Items:", (analysis_df["Late Flag"] == 0).sum())


# ============================================================
# 10. NUMERICAL SUMMARY
# ============================================================

# Select important numerical columns for statistical summary.

print("\n===== NUMERICAL SUMMARY =====")

numeric_columns = [
    "Sales",
    "Order Item Total",
    "Order Profit Per Order",
    "Order Item Quantity",
    "Order Item Discount",
    "Delay Days"
]

# describe() displays count, mean, standard deviation,
# minimum, quartiles and maximum values.

print(analysis_df[numeric_columns].describe())


# ============================================================
# 11. OUTLIER ANALYSIS USING IQR
# ============================================================

# IQR = Q3 - Q1
# Lower Limit = Q1 - 1.5 * IQR
# Upper Limit = Q3 + 1.5 * IQR

# Outliers are identified but not automatically removed.
# They may represent genuine business transactions.

print("\n===== PROFIT OUTLIER ANALYSIS =====")

# Calculate Q1 and Q3 for Profit.
profit_q1 = analysis_df["Order Profit Per Order"].quantile(0.25)
profit_q3 = analysis_df["Order Profit Per Order"].quantile(0.75)

# Calculate Interquartile Range.
profit_iqr = profit_q3 - profit_q1

# Calculate lower and upper outlier limits.
profit_lower = profit_q1 - (1.5 * profit_iqr)
profit_upper = profit_q3 + (1.5 * profit_iqr)

# Identify profit values outside the IQR limits.
profit_outliers = analysis_df[
    (analysis_df["Order Profit Per Order"] < profit_lower) |
    (analysis_df["Order Profit Per Order"] > profit_upper)
]

print("Profit Lower Limit:", profit_lower)
print("Profit Upper Limit:", profit_upper)
print("Profit Outliers:", len(profit_outliers))

# Calculate the percentage of profit outliers.
print(
    "Profit Outlier Percentage:",
    round(len(profit_outliers) / len(analysis_df) * 100, 2),
    "%"
)

# Display a sample of profit outliers.
print("\n===== PROFIT OUTLIER SAMPLE =====")

print(
    profit_outliers[
        ["Category Name", "Sales", "Order Profit Per Order"]
    ].head(10)
)


# ------------------------------------------------------------
# Discount Outlier Analysis
# ------------------------------------------------------------

print("\n===== DISCOUNT OUTLIER ANALYSIS =====")

# Calculate Q1 and Q3 for Discount.
discount_q1 = analysis_df["Order Item Discount"].quantile(0.25)
discount_q3 = analysis_df["Order Item Discount"].quantile(0.75)

# Calculate Interquartile Range.
discount_iqr = discount_q3 - discount_q1

# Calculate lower and upper outlier limits.
discount_lower = discount_q1 - (1.5 * discount_iqr)
discount_upper = discount_q3 + (1.5 * discount_iqr)

# Identify discount values outside the IQR limits.
discount_outliers = analysis_df[
    (analysis_df["Order Item Discount"] < discount_lower) |
    (analysis_df["Order Item Discount"] > discount_upper)
]

print("Discount Lower Limit:", discount_lower)
print("Discount Upper Limit:", discount_upper)
print("Discount Outliers:", len(discount_outliers))

# Calculate the percentage of discount outliers.
print(
    "Discount Outlier Percentage:",
    round(len(discount_outliers) / len(analysis_df) * 100, 2),
    "%"
)

# Display a sample of discount outliers.
print("\n===== DISCOUNT OUTLIER SAMPLE =====")

print(
    discount_outliers[
        ["Category Name", "Sales", "Order Item Discount",
         "Order Profit Per Order"]
    ].head(10)
)


# ============================================================
# 12. CORRELATION ANALYSIS
# ============================================================

# Correlation measures the strength and direction
# of a linear relationship between two numerical columns.
# Correlation does not prove causation.

print("\n===== DISCOUNT VS PROFIT CORRELATION =====")

discount_profit_corr = analysis_df[
    ["Order Item Discount", "Order Profit Per Order"]
].corr()

print(discount_profit_corr)

# A correlation close to zero indicates a very weak
# linear relationship between Discount and Profit.


# ============================================================
# 13. EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

# Analyse late delivery across different business dimensions.
# Late Percentage is calculated at order-item level.
# Cancelled items are excluded from this business analysis.


# ------------------------------------------------------------
# 13.1 LATE DELIVERY BY SHIPPING MODE
# ------------------------------------------------------------

print("\n===== LATE DELIVERY BY SHIPPING MODE =====")

shipping_analysis = analysis_df.groupby("Shipping Mode").agg(
    Total_Order_Items=("Order Item Id", "size"),
    Late_Order_Items=("Late Flag", "sum")
)

# Calculate late delivery percentage.
shipping_analysis["Late_Percentage"] = (
    shipping_analysis["Late_Order_Items"]
    / shipping_analysis["Total_Order_Items"] * 100
).round(2)

# Display shipping modes from highest to lowest late percentage.
print(
    shipping_analysis.sort_values(
        by="Late_Percentage",
        ascending=False
    )
)


# ------------------------------------------------------------
# 13.2 LATE DELIVERY BY REGION
# ------------------------------------------------------------

print("\n===== LATE DELIVERY BY REGION =====")

region_analysis = analysis_df.groupby("Order Region").agg(
    Total_Order_Items=("Order Item Id", "size"),
    Late_Order_Items=("Late Flag", "sum")
)

# Calculate late delivery percentage.
region_analysis["Late_Percentage"] = (
    region_analysis["Late_Order_Items"]
    / region_analysis["Total_Order_Items"] * 100
).round(2)

# Display regions from highest to lowest late percentage.
print(
    region_analysis.sort_values(
        by="Late_Percentage",
        ascending=False
    )
)


# ------------------------------------------------------------
# 13.3 LATE DELIVERY BY PRODUCT CATEGORY
# ------------------------------------------------------------

print("\n===== LATE DELIVERY BY PRODUCT CATEGORY =====")

category_analysis = analysis_df.groupby("Category Name").agg(
    Total_Order_Items=("Order Item Id", "size"),
    Late_Order_Items=("Late Flag", "sum")
)

# Calculate late delivery percentage.
category_analysis["Late_Percentage"] = (
    category_analysis["Late_Order_Items"]
    / category_analysis["Total_Order_Items"] * 100
).round(2)

# Display categories from highest to lowest late percentage.
print(
    category_analysis.sort_values(
        by="Late_Percentage",
        ascending=False
    )
)


# ============================================================
# 14. FINANCIAL IMPACT ANALYSIS
# ============================================================

# Select items marked late.
# These values represent sales and profit associated with
# late items, not actual financial losses caused by delays.

late_impact = analysis_df[analysis_df["Late Flag"] == 1]

print("\n===== LATE DELIVERY FINANCIAL IMPACT =====")

print("Late Order Items:", len(late_impact))
print("Sales Associated With Late Items:", late_impact["Sales"].sum())
print(
    "Profit Associated With Late Items:",
    late_impact["Order Profit Per Order"].sum()
)


# Compare financial performance between late and non-late items

print("\n===== LATE VS NON-LATE FINANCIAL COMPARISON =====")

financial_analysis = analysis_df.groupby("Late Flag").agg(
    Total_Items=("Order Item Id", "count"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Order Profit Per Order", "sum")
)

financial_analysis["Average_Profit_Per_Item"] = (
    financial_analysis["Total_Profit"]
    / financial_analysis["Total_Items"]
)

financial_analysis["Profit_Margin_Percentage"] = (
    financial_analysis["Total_Profit"]
    / financial_analysis["Total_Sales"] * 100
)

financial_analysis = financial_analysis.round(2)

print(financial_analysis)

# Compare average profit and profit margin
# Late Flag 0 = Non-Late
# Late Flag 1 = Late

print("\n===== FINANCIAL DIFFERENCE =====")

average_profit_difference = (
    financial_analysis.loc[0, "Average_Profit_Per_Item"]
    - financial_analysis.loc[1, "Average_Profit_Per_Item"]
)

margin_difference = (
    financial_analysis.loc[0, "Profit_Margin_Percentage"]
    - financial_analysis.loc[1, "Profit_Margin_Percentage"]
)

print("Average Profit Difference:", round(average_profit_difference, 2))
print("Profit Margin Difference:", round(margin_difference, 2), "percentage points")

# These are observed differences, not proof that late delivery
# directly caused lower profit or profit margin.


# ============================================================
# 15. MONTHLY LATE DELIVERY TREND
# ============================================================

# Use Year-Month instead of only month number.
# This keeps different years separate and preserves chronology.

print("\n===== MONTHLY LATE DELIVERY TREND =====")

monthly_analysis = analysis_df.groupby("Year-Month").agg(
    Total_Order_Items=("Order Item Id", "count"),
    Late_Order_Items=("Late Flag", "sum")
)

monthly_analysis["Late_Percentage"] = (
    monthly_analysis["Late_Order_Items"]
    / monthly_analysis["Total_Order_Items"] * 100
).round(2)

print(monthly_analysis)


# ============================================================
# 16. STATISTICAL ANALYSIS – CHI-SQUARE TEST
# ============================================================

# Chi-Square test checks whether two categorical variables
# have a statistically significant association.
#
# P-value < 0.05: statistically significant association.
# P-value >= 0.05: insufficient evidence of association.
#
# Cramer's V measures the strength of association.
# It does not measure causation.


# ------------------------------------------------------------
# 16.1 CHI-SQUARE TEST – SHIPPING MODE
# ------------------------------------------------------------

print("\n===== CHI-SQUARE TEST: SHIPPING MODE =====")

shipping_table = pd.crosstab(
    analysis_df["Shipping Mode"],
    analysis_df["Late Flag"]
)

chi2_shipping, p_shipping, dof_shipping, expected_shipping = (
    chi2_contingency(shipping_table)
)

n_shipping = shipping_table.to_numpy().sum()

cramers_v_shipping = np.sqrt(
    chi2_shipping /
    (n_shipping * min(
        shipping_table.shape[0] - 1,
        shipping_table.shape[1] - 1
    ))
)

print("Chi-Square:", chi2_shipping)
print("P-Value:", p_shipping)
print("Degrees Of Freedom:", dof_shipping)
print("Cramer's V:", cramers_v_shipping)
print("Minimum Expected Frequency:", expected_shipping.min())


# ------------------------------------------------------------
# 16.2 CHI-SQUARE TEST – REGION
# ------------------------------------------------------------

print("\n===== CHI-SQUARE TEST: REGION =====")

region_table = pd.crosstab(
    analysis_df["Order Region"],
    analysis_df["Late Flag"]
)

chi2_region, p_region, dof_region, expected_region = (
    chi2_contingency(region_table)
)

n_region = region_table.to_numpy().sum()

cramers_v_region = np.sqrt(
    chi2_region /
    (n_region * min(
        region_table.shape[0] - 1,
        region_table.shape[1] - 1
    ))
)

print("Chi-Square:", chi2_region)
print("P-Value:", p_region)
print("Degrees Of Freedom:", dof_region)
print("Cramer's V:", cramers_v_region)
print("Minimum Expected Frequency:", expected_region.min())


# ------------------------------------------------------------
# 16.3 CHI-SQUARE TEST – PRODUCT CATEGORY
# ------------------------------------------------------------

print("\n===== CHI-SQUARE TEST: PRODUCT CATEGORY =====")

category_table = pd.crosstab(
    analysis_df["Category Name"],
    analysis_df["Late Flag"]
)

chi2_category, p_category, dof_category, expected_category = (
    chi2_contingency(category_table)
)

n_category = category_table.to_numpy().sum()

cramers_v_category = np.sqrt(
    chi2_category /
    (n_category * min(
        category_table.shape[0] - 1,
        category_table.shape[1] - 1
    ))
)

print("Chi-Square:", chi2_category)
print("P-Value:", p_category)
print("Degrees Of Freedom:", dof_category)
print("Cramer's V:", cramers_v_category)
print("Minimum Expected Frequency:", expected_category.min())


# ============================================================
# 17. DATA VISUALIZATION
# ============================================================

# All charts are kept together in this section.
# These charts help communicate the main business findings.


# ------------------------------------------------------------
# 17.1 SHIPPING MODE – LATE DELIVERY PERCENTAGE
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

sns.barplot(
    x=shipping_analysis.index,
    y=shipping_analysis["Late_Percentage"]
)

plt.title("Late Delivery Percentage by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Late Delivery Percentage (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 17.2 REGION – LATE DELIVERY PERCENTAGE
# ------------------------------------------------------------

region_chart = region_analysis.sort_values(
    by="Late_Percentage",
    ascending=True
)

plt.figure(figsize=(11, 8))

sns.barplot(
    x=region_chart["Late_Percentage"],
    y=region_chart.index
)

plt.title("Late Delivery Percentage by Region")
plt.xlabel("Late Delivery Percentage (%)")
plt.ylabel("Order Region")
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 17.3 MONTHLY LATE DELIVERY TREND
# ------------------------------------------------------------

plt.figure(figsize=(12, 5))

sns.lineplot(
    x=monthly_analysis.index,
    y=monthly_analysis["Late_Percentage"],
    marker="o"
)

plt.title("Monthly Late Delivery Trend")
plt.xlabel("Year-Month")
plt.ylabel("Late Delivery Percentage (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 17.4 PRODUCT CATEGORY – LATE DELIVERY PERCENTAGE
# ------------------------------------------------------------

category_chart = category_analysis.sort_values(
    by="Late_Percentage",
    ascending=True
)

plt.figure(figsize=(12, 10))

sns.barplot(
    x=category_chart["Late_Percentage"],
    y=category_chart.index
)

plt.title("Late Delivery Percentage by Product Category")
plt.xlabel("Late Delivery Percentage (%)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 17.5 AVERAGE PROFIT PER ITEM – LATE VS NON-LATE
# ------------------------------------------------------------

profit_chart = financial_analysis[
    "Average_Profit_Per_Item"
].copy()

profit_chart.index = ["Non-Late", "Late"]

plt.figure(figsize=(7, 5))

sns.barplot(
    x=profit_chart.index,
    y=profit_chart.values
)

plt.title("Average Profit Per Item: Late vs Non-Late")
plt.xlabel("Delivery Status")
plt.ylabel("Average Profit Per Item")
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 17.6 PROFIT MARGIN – LATE VS NON-LATE
# ------------------------------------------------------------

margin_chart = financial_analysis[
    "Profit_Margin_Percentage"
].copy()

margin_chart.index = ["Non-Late", "Late"]

plt.figure(figsize=(7, 5))

sns.barplot(
    x=margin_chart.index,
    y=margin_chart.values
)

plt.title("Profit Margin: Late vs Non-Late")
plt.xlabel("Delivery Status")
plt.ylabel("Profit Margin (%)")
plt.tight_layout()
plt.show()


# ============================================================
# 18. SAVE CLEANED DATASET
# ============================================================

# Save the cleaned dataset separately.
# The original raw CSV remains unchanged.

cleaned_file_path = os.path.join(
    processed_path,
    "DataCo_Cleaned.csv"
)

df.to_csv(cleaned_file_path, index=False)

print("\n===== CLEANED DATASET SAVED =====")
print(cleaned_file_path)


# ============================================================
# 19. SAVE DATA QUALITY LOG
# ============================================================

# This log records the missing values before and after cleaning.
# It helps document the data quality checks performed.

data_quality_log = pd.DataFrame({
    "Column": missing_before.index,
    "Missing_Before_Cleaning": missing_before.values
})

data_quality_log["Missing_After_Cleaning"] = (
    data_quality_log["Column"].map(df.isnull().sum())
)

data_quality_log["Action"] = data_quality_log["Column"].apply(
    lambda column:
    "Column removed"
    if column in columns_to_drop and column not in df.columns
    else "Retained"
)

quality_log_path = os.path.join(
    documentation_path,
    "Data_Quality_Log.csv"
)

data_quality_log.to_csv(quality_log_path, index=False)

print("\n===== DATA QUALITY LOG SAVED =====")
print(quality_log_path)


# ============================================================
# 20. FINAL DATASET VALIDATION
# ============================================================

print("\n===== FINAL DATASET VALIDATION =====")

print("Final Shape:", df.shape)
print("Total Missing Values:", df.isnull().sum().sum())
print("Total Duplicate Rows:", df.duplicated().sum())

print("\n===== PYTHON ANALYSIS COMPLETED =====")