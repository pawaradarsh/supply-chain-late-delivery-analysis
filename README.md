# Late Delivery & Profitability Analysis – Supply Chain Analytics

## Project Overview

An end-to-end analysis of late deliveries and their relationship with profitability, using Python, MySQL and Power BI. It covers orders from January 2015 to January 2018.

**Headline result:** 57.29% of non-cancelled order items (98,977 of 172,765) were delivered later than scheduled.

## Business Problem

Management needs to know:

- How widespread is late delivery?
- Where is it concentrated?
- How do late and non-late items differ in profitability?
- What should be acted on first?

## Dataset

| Item | Detail |
|---|---|
| Source | [DataCo Smart Supply Chain Dataset](https://data.mendeley.com/datasets/8gx2fvg2k6/5) by Constante, Silva and Pereira, CC BY 4.0. Cleaned and extended with new columns for this project. |
| Raw size | 180,519 rows, 53 columns |
| Grain | One row per order item (not per order) |
| Orders / Customers / Products | 65,752 / 20,652 / 118 |

The data files are not included in this repository.

## Tools and Technologies

- **Python:** pandas, NumPy, Matplotlib, Seaborn, SciPy
- **Database:** MySQL 8.0, MySQL Workbench
- **Visualization:** Power BI, DAX

## Workflow

1. Inspected and cleaned the data in Python.
2. Created new features and performed EDA and statistical tests.
3. Built a star schema in MySQL and answered business questions with SQL.
4. Built a two-page Power BI dashboard on the cleaned dataset.

## Data Cleaning and Preparation

- Removed 8 columns that were empty, not needed, or contained personal information.
- Converted order and shipping dates to datetime.
- Added `Delay Days`, `Late Flag` (1 if Delay Days > 0), `Order Month` and `Year-Month`.
- Excluded 7,754 cancelled items (4.30%) from the business analysis.

## Analysis and Methodology

**Statistical tests** (Chi-square with Cramer's V, association with late delivery):

| Variable | P-value | Cramer's V | Result |
|---|---:|---:|---|
| Shipping Mode | < 0.001 | 0.482 | Strong association |
| Order Region | < 0.001 | 0.021 | Significant but very weak |
| Product Category | 0.581 | 0.016 | No significant association |

**SQL:** A star schema with one fact table and five dimension tables (customer, product, geography, shipping, date). Joins, aggregations, `CASE` expressions and views were used to answer 12 business questions.

## Key Business Insights

| Shipping Mode | Late Delivery % | Avg Scheduled Days | Avg Actual Days |
|---|---:|---:|---:|
| First Class | 100.00% | 1.00 | 2.00 |
| Second Class | 79.83% | 2.00 | 3.99 |
| Same Day | 47.93% | 0.00 | 0.48 |
| Standard Class | 39.77% | 4.00 | 3.99 |

- **Shipping mode matters most** among the variables tested. First and Second Class hold 34.91% of items but 54.05% of late items.
- **Standard Class has the lowest late rate but the most late items** (41,023) because of its high volume.
- **Regional differences are small.** Central Africa is highest (60.15%) and Canada is lowest (51.60%).
- **Late items have a slightly lower profit margin** (10.63% vs 11.04%). This does not prove that delay caused it.
- **The monthly late rate stays between 55.17% and 59.31%**, so the problem is persistent.

## Business Recommendations

1. Review First Class and Second Class delivery promises first.
2. Find whether delays come from unrealistic schedules or slow processing and transport.
3. Track the late rate by shipping mode every month, with a target for each mode.
4. Investigate Central Africa as a secondary priority.
5. Collect delay-related cost data (refunds, penalties) to measure the business impact.

## Dashboard Preview

### Executive Summary

![Executive Summary](images/executive_summary.png)

### Delivery Performance & Profit Impact

![Delivery Performance and Profit Impact](images/delivery_profit_impact.png)

## Project Folder Structure

```text
├── Python/scripts     Python workflow
├── MySQL/schema       Table creation and validation
├── MySQL/queries      Business queries and views
├── power_bi           Power BI dashboard
├── documentation      Project documentation
├── images             Dashboard screenshots
└── README.md
```

## Limitations

- The data is historical (2015 to January 2018).
- No delay-cost data is available, so actual profit loss cannot be measured.
- The analysis is observational and does not establish cause.
- Items from the same order are not fully independent, which can overstate statistical significance.
- Pending and processing orders are included, so 57.29% is not strictly a completed-delivery rate.

## Conclusion

Late delivery affects more than half of the analysed order items and is most strongly associated with shipping mode. The profit difference between late and non-late items is small. The clearest next step is to examine First Class and Second Class delivery commitments.
