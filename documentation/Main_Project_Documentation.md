# Late Delivery & Pofitability Analysis – Supply Chain Analytics

## 1. Project Overview

An end-to-end analysis of late deliveries and their relationship with profitability, built with Python, MySQL and Power BI on the DataCo Smart Supply Chain Dataset (orders from January 2015 to January 2018).

**Headline result:** 57.29% of non-cancelled order items (98,977 of 172,765) were delivered later than scheduled. Shipping Mode showed by far the strongest association with lateness.

## 2. Business Problem

Management needs to know how widespread late delivery is, where it is concentrated, how late and non-late items differ in profitability, and what to act on first.

## 3. Project Objectives

1. Compare late delivery rates across shipping modes, regions and product categories.
2. Track the monthly late delivery trend.
3. Compare sales, profit and margin for late and non-late items.
4. Test whether the observed differences are statistically meaningful.
5. Present the findings in a management dashboard with recommendations.

The analysis follows four questions: **What happened? Where did it happen? Why does it matter? What should management do?**

## 4. Dataset Information

| Item | Detail |
|---|---|
| Source | DataCo Smart Supply Chain Dataset (Kaggle) |
| Raw size | 180,519 rows, 53 columns |
| Encoding | latin1 |
| Order period | 1 January 2015 to 31 January 2018 |
| Orders / Customers / Products | 65,752 / 20,652 / 118 |

## 5. Dataset Grain and Data Structure

Each row is one **order item**, not one order. `Order Item Id` is unique; `Order Id` repeats when an order has several items (1 to 5 items, 2.75 on average). All counts and percentages in this project are at order-item level.

## 6. Tools and Technologies

| Tool | Used for |
|---|---|
| Python (pandas, NumPy, Matplotlib, Seaborn, SciPy) | Cleaning, feature engineering, EDA, statistical tests |
| MySQL 8.0 and MySQL Workbench | Star schema, business queries, views |
| Power BI and DAX | Interactive two-page dashboard |

## 7. Folder Structure

```text
Supply_Chain_Analytics_Project
├── Python
│   └── scripts          01_dataset_inspection.py (full Python workflow)
├── MySQL
│   ├── schema           Dimension tables, fact table, validation
│   └── queries          Business queries and views
├── power_bi             Late_Delivery_Profitability_Dashboard.pbix
├── images               Dashboard screenshots
└── documentation
    
```

## 8. Python Data Cleaning Process

| Missing values found | Count |
|---|---:|
| Product Description | 180,519 |
| Order Zipcode | 155,679 |
| Customer Lname | 8 |
| Customer Zipcode | 3 |

- **Removed 8 columns:** Product Description, Order Zipcode, Customer Email, Customer Fname, Customer Lname, Customer Password, Customer Street and Customer Zipcode. They were empty, not needed, or contained personal information.
- Converted order and shipping dates to datetime, with no conversion failures.
- **Result:** 180,519 rows, 49 columns (including 4 new features), no missing values, no duplicate rows.

### Cancellation handling

7,754 items (4.30%) have `Delivery Status = 'Shipping canceled'`. Of these, 4,423 carry a Late Flag of 1 although they were cancelled.

They are **retained** in the cleaned file and fact table, and **excluded** from the business analysis. This leaves **172,765 items**.

## 9. Feature Engineering

| Feature | Definition |
|---|---|
| Delay Days | Actual shipping days − Scheduled shipping days |
| Late Flag | 1 if Delay Days > 0, otherwise 0 |
| Order Month | Month number of the order date |
| Year-Month | Year and month, so that different years stay separate |

For non-cancelled items, Late Flag matches the dataset's `Delivery Status` exactly: all "Late delivery" items are flagged 1, and all "Advance shipping" and "Shipping on time" items are flagged 0.

## 10. Exploratory Data Analysis

### Delivery status (non-cancelled items)

| Status | Items | Share |
|---|---:|---:|
| Late delivery | 98,977 | 57.29% |
| Advance shipping | 41,592 | 24.07% |
| Shipping on time | 32,196 | 18.64% |

### Outliers (IQR method)

| Measure | Outliers | Share |
|---|---:|---:|
| Profit per item | 18,118 | 10.49% |
| Discount amount per item | 7,216 | 4.18% |

Profit ranges from −4,274.98 to 911.80. Outliers were identified but not removed, because they may be genuine transactions.

### Discount and profit

The correlation between discount **amount** and profit is 0.068, which indicates a very weak linear relationship. The discount **rate** bands in Section 14 show average profit falling as the rate rises. These are different measures, and neither shows that discounts cause a change in profit.

## 11. Statistical Analysis

Chi-square tests checked whether Late Flag is associated with each variable. Cramer's V measures how strong that association is.

| Variable | Chi-square | df | P-value | Cramer's V | Interpretation |
|---|---:|---:|---:|---:|---|
| Shipping Mode | 40,058.67 | 3 | < 0.001 | 0.482 | Significant, strong association |
| Order Region | 76.59 | 22 | < 0.001 | 0.021 | Significant, but very weak |
| Product Category | 46.35 | 49 | 0.581 | 0.016 | No significant association found |

With a very large sample, small differences can be statistically significant. Region is an example. These tests do not show causation.

## 12. MySQL Database Design

- **Database:** `supply_chain_analysis`
- **Staging table:** `stg_supply_chain`, loaded with all 180,519 cleaned rows
- **Model:** one fact table and five dimension tables
- **Validation:** unique Order Item Ids, no duplicates, no missing Late Flag values, and referential integrity between fact and dimension tables

## 13. Star Schema Explanation

| Table | Rows | Contents | Key |
|---|---:|---|---|
| `fact_orders` | 180,519 | Sales, profit, discount, quantity, shipping days, Late Flag, statuses | `Order Item Id` |
| `dim_customer` | 20,652 | Customer location and segment | `Customer_Key` |
| `dim_product` | 118 | Product, category, department | `Product_Key` |
| `dim_geo` | 3,772 | Market, region, country, state, city of the order | `Geo_Key` |
| `dim_shipping` | 4 | Shipping mode and scheduled days | `Shipping_Key` |
| `dim_date` | 1,127 | Date, year, quarter, month, Year-Month | `Date_Key` |

The fact table holds the measures at order-item level, and each dimension describes one business perspective. This keeps descriptive data in one place and makes queries easier to read. Surrogate keys and foreign keys connect the tables.

## 14. SQL Business Questions and Findings

All questions exclude cancelled items. Techniques used in the queries include joins, aggregations, `CASE` expressions and views.

| # | Question | Main finding |
|---|---|---|
| Q1 | What is the overall late rate? | 57.29% (98,977 of 172,765) |
| Q2 | Which shipping mode is late most often? | First Class, 100.00% |
| Q3 | Which region is late most often? | Central Africa, 60.15%; lowest is Canada, 51.60% |
| Q4 | Which category is late most often? | Golf Bags & Carts, 68.85% (only 61 items) |
| Q5 | How does the late rate change by month? | 55.17% to 59.31% |
| Q6 | How does profit differ for late items? | Margin 10.63% vs 11.04% |
| Q7 | What value is associated with late items? | Sales $20.13M, profit $2.14M |
| Q8 | Does the late rate differ by order status? | Narrow range, 55.59% to 57.90% |
| Q9 | Where are negative-profit items most common? | Men's Clothing, 24.24% (48 of 198) |
| Q10 | How does profit differ by discount band? | Average profit falls from $23.75 to $18.88 |
| Q11 | Does the late rate differ by segment? | 57.08% to 57.59% |
| Q12 | Which products have the highest sales? | Field & Stream Gun Fire Safe, $6.64M |

### Shipping mode (Q2)

| Shipping Mode | Items | Late Items | Late % |
|---|---:|---:|---:|
| First Class | 26,513 | 26,513 | 100.00% |
| Second Class | 33,806 | 26,987 | 79.83% |
| Same Day | 9,293 | 4,454 | 47.93% |
| Standard Class | 103,153 | 41,023 | 39.77% |

### Late vs non-late items (Q6)

| Metric | Non-Late | Late |
|---|---:|---:|
| Items | 73,788 | 98,977 |
| Sales | $15,088,034.39 | $20,126,395.27 |
| Profit | $1,666,368.95 | $2,140,051.68 |
| Average profit per item | $22.58 | $21.62 |
| Profit margin | 11.04% | 10.63% |

Margin is profit divided by `Sales`, which is the value before discount.

### Discount bands (Q10)

| Band (discount rate) | Items | Average rate | Average profit | Negative-profit items |
|---|---:|---:|---:|---:|
| Low (below 10%) | 86,442 | 4.11% | $23.75 | 16,041 |
| Medium (10% to below 20%) | 67,121 | 14.43% | $20.72 | 12,640 |
| High (20% and above) | 19,202 | 22.49% | $18.88 | 3,614 |

### Views

- `vw_shipping_late_performance`: items, late items and late percentage by shipping mode.
- `vw_monthly_delivery_trend`: the same measures by Year-Month.

## 15. Power BI Dashboard – Page 1: Executive Summary

- **Slicers:** Year, Shipping Mode, Order Region, Market
- **KPI cards:** Total Order Items (172,765), Late Delivery % (57.29%), Total Sales ($35.21M), Total Profit ($3.81M), Profit Margin (10.81%)
- **Visuals:** Monthly late delivery trend, late delivery % by shipping mode, average profit per item (late vs non-late), sales by market
- **Text panel:** Key insights and management recommendations

## 16. Power BI Dashboard – Page 2: Delivery Performance & Profit Impact

- **KPI cards:** Late Items (98,977), Non-Late Items (73,788), Late Profit Margin (10.63%), Non-Late Profit Margin (11.04%)
- **Visuals:** Top 8 regions by late delivery %, scheduled vs actual shipping days by shipping mode, top 5 categories by order items (with late delivery % and profit margin)
- **Text panel:** Key insights and management recommendations

The shipping-days measures use `CALCULATE` to exclude cancelled shipments.

### Scheduled vs actual shipping days

| Shipping Mode | Average scheduled days | Average actual days | Late % |
|---|---:|---:|---:|
| Standard Class | 4.00 | 3.99 | 39.77% |
| Second Class | 2.00 | 3.99 | 79.83% |
| First Class | 1.00 | 2.00 | 100.00% |
| Same Day | 0.00 | 0.48 | 47.93% |

First Class is scheduled for 1 day and averages 2.00 actual days, and every non-cancelled First Class item was late. Second Class averages about two days more than scheduled.

## 17. Key Business Insights

1. **Late delivery is widespread:** more than half of non-cancelled items were late.
2. **Shipping Mode matters most among the variables tested.** First and Second Class hold 34.91% of items but 54.05% of late items.
3. **Standard Class has the lowest late rate but the most late items** (41,023), because of its high volume.
4. **Regional differences are small** relative to the shipping mode differences.
5. **Category differences are not statistically significant.** High percentages in small categories should be read with caution.
6. **Late items have a slightly lower margin** (0.41 percentage points) and average profit ($0.96). This does not show that delay caused it.
7. **The monthly rate is stable**, so lateness is a persistent issue rather than a short-term spike.

## 18. Management Recommendations

1. **Review First Class and Second Class first.** Compare the promised shipping days with what carriers and warehouses can actually achieve.
2. **Investigate the cause before changing anything.** Check whether the delay comes from unrealistic schedules or from slow processing and transport.
3. **Track late rate by shipping mode every month**, with a target agreed for each mode.
4. **Investigate Central Africa as a secondary priority.** It has the highest late rate (60.15%), but regional differences are small overall.
5. **Review high-discount items** for profitability, as a separate question from delivery delay.
6. **Collect data on carriers, warehouse processing times and delay-related costs** (refunds, penalties, repeat purchases) to measure the real business impact.

## 19. Project Limitations

- The data is historical (2015–January 2018).
- There is no data on delay-related costs, so actual profit leakage cannot be measured. Sales and profit of late items are associated values, not losses.
- The analysis is observational and cannot establish causation.
- Items from the same order are not fully independent, which can overstate statistical significance in the chi-square tests.
- `Order Profit Per Order` is treated as an item-level value despite its name.
- Pending and processing orders remain in the analysis, so 57.29% is not strictly a completed-delivery rate.
- Monthly item volume falls sharply from October 2017, so later months are not directly comparable in volume.

## 20. Conclusion

The project turned a 180,519-row order-item dataset into a cleaned file, a star schema and a two-page dashboard. It shows that late delivery affects 57.29% of non-cancelled items and is most strongly associated with shipping mode. The profit difference between late and non-late items is small. The clearest next action is to examine First Class and Second Class delivery commitments, and to collect cost data before making any claim about profit leakage.
