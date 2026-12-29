-- Supply Chain – Late Delivery & Profitability Analysis
-- File: 01_dimension_tables.sql
-- Purpose: Create the five dimension tables and assign surrogate primary keys.
-- Note: These statements document the work already completed in MySQL Workbench.
-- Do not re-run against the existing tables unless you intentionally rebuild the schema.

USE supply_chain_analysis;

-- 1. Customer dimension
CREATE TABLE dim_customer AS
SELECT DISTINCT
    `Customer Id`,
    `Customer City`,
    `Customer Country`,
    `Customer State`,
    `Customer Segment`
FROM stg_supply_chain;

ALTER TABLE dim_customer
ADD COLUMN Customer_Key INT NOT NULL AUTO_INCREMENT PRIMARY KEY FIRST;


-- 2. Product dimension
CREATE TABLE dim_product AS
SELECT DISTINCT
    `Product Card Id`,
    `Product Name`,
    `Product Category Id`,
    `Category Id`,
    `Category Name`,
    `Department Id`,
    `Department Name`,
    `Product Price`,
    `Product Status`
FROM stg_supply_chain;

ALTER TABLE dim_product
ADD COLUMN Product_Key INT NOT NULL AUTO_INCREMENT PRIMARY KEY FIRST;


-- 3. Geography dimension
CREATE TABLE dim_geo AS
SELECT DISTINCT
    `Market`,
    `Order Region`,
    `Order Country`,
    `Order State`,
    `Order City`
FROM stg_supply_chain;

ALTER TABLE dim_geo
ADD COLUMN Geo_Key INT NOT NULL AUTO_INCREMENT PRIMARY KEY FIRST;


-- 4. Shipping dimension
CREATE TABLE dim_shipping AS
SELECT DISTINCT
    `Shipping Mode`,
    `Days for shipment (scheduled)`
FROM stg_supply_chain;

ALTER TABLE dim_shipping
ADD COLUMN Shipping_Key INT NOT NULL AUTO_INCREMENT PRIMARY KEY FIRST;


-- 5. Date dimension
CREATE TABLE dim_date AS
SELECT DISTINCT
    DATE(`order date (DateOrders)`) AS Order_Date,
    YEAR(`order date (DateOrders)`) AS Order_Year,
    MONTH(`order date (DateOrders)`) AS Order_Month,
    MONTHNAME(`order date (DateOrders)`) AS Month_Name,
    QUARTER(`order date (DateOrders)`) AS Order_Quarter,
    `Year-Month`
FROM stg_supply_chain;

ALTER TABLE dim_date
ADD COLUMN Date_Key INT NOT NULL AUTO_INCREMENT PRIMARY KEY FIRST;
