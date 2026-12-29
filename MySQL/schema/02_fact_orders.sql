-- Supply Chain – Late Delivery & Profitability Analysis
-- File: 02_fact_orders.sql
-- Grain: One row per Order Item.
-- Note: This documents the fact table creation and relationships already completed.
-- Do not re-run against the existing table unless you intentionally rebuild the schema.

USE supply_chain_analysis;

CREATE TABLE fact_orders AS
SELECT
    st.`Order Item Id`,
    st.`Order Id`,

    c.Customer_Key,
    p.Product_Key,
    g.Geo_Key,
    s.Shipping_Key,
    d.Date_Key,

    st.`Sales`,
    st.`Sales per customer`,
    st.`Order Item Total`,
    st.`Order Profit Per Order`,
    st.`Benefit per order`,
    st.`Order Item Discount`,
    st.`Order Item Discount Rate`,
    st.`Order Item Product Price`,
    st.`Order Item Quantity`,
    st.`Order Item Profit Ratio`,

    st.`Days for shipping (real)`,
    st.`Days for shipment (scheduled)`,
    st.`Delay Days`,
    st.`Late Flag`,

    st.`Delivery Status`,
    st.`Order Status`,
    st.`Type`

FROM stg_supply_chain st

LEFT JOIN dim_customer c
    ON st.`Customer Id` = c.`Customer Id`

LEFT JOIN dim_product p
    ON st.`Product Card Id` = p.`Product Card Id`

LEFT JOIN dim_geo g
    ON st.`Market` = g.`Market`
    AND st.`Order Region` = g.`Order Region`
    AND st.`Order Country` = g.`Order Country`
    AND st.`Order State` = g.`Order State`
    AND st.`Order City` = g.`Order City`

LEFT JOIN dim_shipping s
    ON st.`Shipping Mode` = s.`Shipping Mode`
    AND st.`Days for shipment (scheduled)` =
        s.`Days for shipment (scheduled)`

LEFT JOIN dim_date d
    ON DATE(st.`order date (DateOrders)`) = d.`Order_Date`;


-- Primary key: one unique row per Order Item
ALTER TABLE fact_orders
ADD PRIMARY KEY (`Order Item Id`);


-- Foreign keys: connect the fact table to the dimensions
ALTER TABLE fact_orders
ADD CONSTRAINT fk_fact_customer
FOREIGN KEY (Customer_Key)
REFERENCES dim_customer(Customer_Key),

ADD CONSTRAINT fk_fact_product
FOREIGN KEY (Product_Key)
REFERENCES dim_product(Product_Key),

ADD CONSTRAINT fk_fact_geo
FOREIGN KEY (Geo_Key)
REFERENCES dim_geo(Geo_Key),

ADD CONSTRAINT fk_fact_shipping
FOREIGN KEY (Shipping_Key)
REFERENCES dim_shipping(Shipping_Key),

ADD CONSTRAINT fk_fact_date
FOREIGN KEY (Date_Key)
REFERENCES dim_date(Date_Key);
