-- Supply Chain – Late Delivery & Profitability Analysis
-- File: 03_schema_validation.sql
-- Validation checks for staging, dimensions, fact table and key relationships.

USE supply_chain_analysis;

-- Staging table validation
SELECT
    COUNT(*) AS Total_Rows,
    COUNT(DISTINCT `Order Item Id`) AS Unique_Order_Items,
    COUNT(DISTINCT `Order Id`) AS Unique_Orders,
    SUM(`Late Flag` IS NULL) AS Missing_Late_Flag
FROM stg_supply_chain;

-- Duplicate Order Item check in staging
SELECT
    `Order Item Id`,
    COUNT(*) AS Duplicate_Count
FROM stg_supply_chain
GROUP BY `Order Item Id`
HAVING COUNT(*) > 1;

-- Dimension row counts
SELECT 'dim_customer' AS Table_Name, COUNT(*) AS Total_Rows FROM dim_customer
UNION ALL
SELECT 'dim_product', COUNT(*) FROM dim_product
UNION ALL
SELECT 'dim_geo', COUNT(*) FROM dim_geo
UNION ALL
SELECT 'dim_shipping', COUNT(*) FROM dim_shipping
UNION ALL
SELECT 'dim_date', COUNT(*) FROM dim_date;

-- Fact table validation
SELECT
    COUNT(*) AS Total_Rows,
    COUNT(DISTINCT `Order Item Id`) AS Unique_Order_Items,
    COUNT(DISTINCT `Order Id`) AS Unique_Orders
FROM fact_orders;

-- Missing dimension key check in fact table
SELECT
    SUM(Customer_Key IS NULL) AS Missing_Customers,
    SUM(Product_Key IS NULL) AS Missing_Products,
    SUM(Geo_Key IS NULL) AS Missing_Geographies,
    SUM(Shipping_Key IS NULL) AS Missing_Shipping,
    SUM(Date_Key IS NULL) AS Missing_Dates
FROM fact_orders;
