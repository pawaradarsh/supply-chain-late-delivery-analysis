-- File: 00_staging_import.sql
-- Purpose: Create the staging table and load the cleaned CSV (180,519 rows).
-- Run before 01_dimension_tables.sql. Requires LOCAL INFILE to be enabled.
-- Do not re-run against an existing table unless you are rebuilding the database.
-- Change the file path below to match your computer.

CREATE DATABASE IF NOT EXISTS supply_chain_analysis;
USE supply_chain_analysis;

CREATE TABLE stg_supply_chain (
  `Type` VARCHAR(50),
  `Days for shipping (real)` INT,
  `Days for shipment (scheduled)` INT,
  `Benefit per order` DOUBLE,
  `Sales per customer` DOUBLE,
  `Delivery Status` VARCHAR(100),
  `Late_delivery_risk` INT,
  `Category Id` INT,
  `Category Name` VARCHAR(150),
  `Customer City` VARCHAR(150),
  `Customer Country` VARCHAR(150),
  `Customer Id` INT,
  `Customer Segment` VARCHAR(100),
  `Customer State` VARCHAR(150),
  `Department Id` INT,
  `Department Name` VARCHAR(150),
  `Latitude` DOUBLE,
  `Longitude` DOUBLE,
  `Market` VARCHAR(100),
  `Order City` VARCHAR(150),
  `Order Country` VARCHAR(150),
  `Order Customer Id` INT,
  `order date (DateOrders)` DATETIME,
  `Order Id` INT,
  `Order Item Cardprod Id` INT,
  `Order Item Discount` DOUBLE,
  `Order Item Discount Rate` DOUBLE,
  `Order Item Id` INT,
  `Order Item Product Price` DOUBLE,
  `Order Item Profit Ratio` DOUBLE,
  `Order Item Quantity` INT,
  `Sales` DOUBLE,
  `Order Item Total` DOUBLE,
  `Order Profit Per Order` DOUBLE,
  `Order Region` VARCHAR(150),
  `Order State` VARCHAR(150),
  `Order Status` VARCHAR(100),
  `Product Card Id` INT,
  `Product Category Id` INT,
  `Product Image` TEXT,
  `Product Name` VARCHAR(255),
  `Product Price` DOUBLE,
  `Product Status` INT,
  `shipping date (DateOrders)` DATETIME,
  `Shipping Mode` VARCHAR(100),
  `Delay Days` INT,
  `Late Flag` INT,
  `Order Month` INT,
  `Year-Month` VARCHAR(10)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOAD DATA LOCAL INFILE
'path/to/DataCo_Cleaned.csv'
INTO TABLE stg_supply_chain
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 LINES;

SELECT COUNT(*) AS Total_Rows FROM stg_supply_chain;
