-- Supply Chain – Late Delivery & Profit Leakage Analysis
-- Final MySQL Business Analysis Queries and Views
-- All delivery analyses exclude Delivery Status = 'Shipping canceled'.
USE supply_chain_analysis;

-- Q1 Overall non-cancelled Late Flag rate
SELECT COUNT(*) AS Total_Order_Items,
       SUM(`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(`Late Flag`)*100.0/COUNT(*),2) AS Late_Delivery_Percentage
FROM fact_orders
WHERE `Delivery Status` <> 'Shipping canceled';

-- Q2 Shipping Mode
SELECT s.`Shipping Mode`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders f JOIN dim_shipping s ON f.Shipping_Key=s.Shipping_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY s.`Shipping Mode` ORDER BY Late_Percentage DESC;

-- Q3 Region
SELECT g.`Order Region`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders f JOIN dim_geo g ON f.Geo_Key=g.Geo_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY g.`Order Region` ORDER BY Late_Percentage DESC;

-- Q4 Product Category
SELECT p.`Category Name`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders f JOIN dim_product p ON f.Product_Key=p.Product_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY p.`Category Name` ORDER BY Late_Percentage DESC;

-- Q5 Monthly trend
SELECT d.`Year-Month`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders f JOIN dim_date d ON f.Date_Key=d.Date_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY d.`Year-Month` ORDER BY d.`Year-Month`;

-- Q6 Profit: Late vs Not Late
SELECT CASE WHEN `Late Flag`=1 THEN 'Late' ELSE 'Not Late' END AS Delivery_Group,
       COUNT(*) AS Total_Order_Items, ROUND(SUM(Sales),2) AS Total_Sales,
       ROUND(SUM(`Order Profit Per Order`),2) AS Total_Profit,
       ROUND(AVG(`Order Profit Per Order`),2) AS Average_Profit,
       ROUND(SUM(`Order Profit Per Order`)*100.0/SUM(Sales),2) AS Profit_Margin_Percentage
FROM fact_orders
WHERE `Delivery Status` <> 'Shipping canceled'
GROUP BY `Late Flag`;

-- Q7 Financial values associated with Late items (not causal loss)
SELECT COUNT(*) AS Late_Order_Items, ROUND(SUM(Sales),2) AS Late_Items_Sales,
       ROUND(SUM(`Order Profit Per Order`),2) AS Late_Items_Profit,
       ROUND(AVG(Sales),2) AS Average_Sales_Per_Item,
       ROUND(AVG(`Order Profit Per Order`),2) AS Average_Profit_Per_Item
FROM fact_orders
WHERE `Late Flag`=1 AND `Delivery Status` <> 'Shipping canceled';

-- Q8 Late percentage by Order Status
SELECT `Order Status`, COUNT(*) AS Total_Order_Items,
       SUM(`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders
WHERE `Delivery Status` <> 'Shipping canceled'
GROUP BY `Order Status` ORDER BY Late_Percentage DESC;

-- Q9 Negative-profit items by Product Category
SELECT p.`Category Name`, COUNT(*) AS Total_Order_Items,
       SUM(CASE WHEN f.`Order Profit Per Order`<0 THEN 1 ELSE 0 END) AS Negative_Profit_Items,
       ROUND(SUM(CASE WHEN f.`Order Profit Per Order`<0 THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS Negative_Profit_Percentage,
       ROUND(SUM(f.`Order Profit Per Order`),2) AS Total_Profit
FROM fact_orders f JOIN dim_product p ON f.Product_Key=p.Product_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY p.`Category Name` ORDER BY Negative_Profit_Percentage DESC;

-- Q10 Discount group vs profitability
SELECT CASE WHEN `Order Item Discount Rate`<0.10 THEN 'Low Discount'
            WHEN `Order Item Discount Rate`<0.20 THEN 'Medium Discount'
            ELSE 'High Discount' END AS Discount_Group,
       COUNT(*) AS Total_Order_Items,
       ROUND(AVG(`Order Item Discount Rate`)*100,2) AS Average_Discount_Percentage,
       ROUND(AVG(`Order Profit Per Order`),2) AS Average_Profit,
       SUM(CASE WHEN `Order Profit Per Order`<0 THEN 1 ELSE 0 END) AS Negative_Profit_Items
FROM fact_orders
WHERE `Delivery Status` <> 'Shipping canceled'
GROUP BY Discount_Group ORDER BY Average_Discount_Percentage;

-- Q11 Customer Segment
SELECT c.`Customer Segment`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage,
       ROUND(SUM(f.`Order Profit Per Order`),2) AS Total_Profit
FROM fact_orders f JOIN dim_customer c ON f.Customer_Key=c.Customer_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY c.`Customer Segment` ORDER BY Late_Percentage DESC;

-- Q12 Top 10 Products by Sales
SELECT p.`Product Name`, COUNT(*) AS Total_Order_Items,
       ROUND(SUM(f.Sales),2) AS Total_Sales,
       ROUND(SUM(f.`Order Profit Per Order`),2) AS Total_Profit,
       ROUND(SUM(f.`Order Profit Per Order`)*100.0/SUM(f.Sales),2) AS Profit_Margin_Percentage
FROM fact_orders f JOIN dim_product p ON f.Product_Key=p.Product_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY p.`Product Name` ORDER BY Total_Sales DESC LIMIT 10;

-- VIEW 1 Shipping Mode Performance
CREATE OR REPLACE VIEW vw_shipping_late_performance AS
SELECT s.`Shipping Mode`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders f JOIN dim_shipping s ON f.Shipping_Key=s.Shipping_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY s.`Shipping Mode`;

-- VIEW 2 Monthly Delivery Trend
CREATE OR REPLACE VIEW vw_monthly_delivery_trend AS
SELECT d.`Year-Month`, COUNT(*) AS Total_Order_Items,
       SUM(f.`Late Flag`) AS Late_Order_Items,
       ROUND(SUM(f.`Late Flag`)*100.0/COUNT(*),2) AS Late_Percentage
FROM fact_orders f JOIN dim_date d ON f.Date_Key=d.Date_Key
WHERE f.`Delivery Status` <> 'Shipping canceled'
GROUP BY d.`Year-Month`;
