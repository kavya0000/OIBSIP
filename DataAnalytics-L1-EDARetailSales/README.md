# EDA on Retail Sales

**Oasis Infobyte Internship | Data Analytics | Level 1, Task 1: EDA on Retail Sales**
**Intern:** Poleboina Kavya

## Project overview

This project explores 1,000 retail transactions to understand sales performance, customer demographics, product-category performance, price points, and sales trends over time. The analysis concludes with practical business recommendations.

> **Note on "top 10 products":** this dataset contains only 3 product categories and no individual product names, so a true top-10 product ranking is not possible. As the closest equivalent, the notebook ranks the top 10 **Category + Price-point combinations** (`top10_items.png`).

## Dataset

- **File:** `retail_sales_dataset.csv` (1,000 transactions, 9 columns)
- **Fields:** Transaction ID, Date, Customer ID, Gender, Age, Product Category, Quantity, Price per Unit, Total Amount
- **Data quality:** No missing values and no duplicate rows
- **Date range:** 1 January 2023 to 1 January 2024. January 2024 contains only one day of data and is excluded from monthly trend comparisons.

## Analysis performed

1. Inspected dataset shape, data types, missing values, and duplicate rows.
2. Calculated descriptive statistics for Age, Quantity, Price per Unit, and Total Amount.
3. Compared revenue and quantity across product categories and price points.
4. Explored customer demographics, including gender and age groups.
5. Analyzed monthly and quarterly sales trends.
6. Examined correlations among numerical variables.
7. Summarized findings and developed four business recommendations.

## Key findings

- Total sales: **456,000** across **2,514 units**; average transaction amount: **456**.
- Electronics (156,905), Clothing (155,580), and Beauty (143,515) generated similar revenue.
- Items priced 300 or 500 represented 39.6% of transactions and 88.4% of revenue.
- Average transaction spending was similar for men (456.5) and women (455.4).
- Q4 was the strongest quarter (126,190), while Q3 was the weakest (96,045).
- May was the strongest month (53,150), and September was the weakest (23,620).
- Price per Unit had a strong positive correlation with Total Amount (0.85); Age had very little correlation.

## Business recommendations

1. Prioritize stock planning and promotions for higher-priced items, while monitoring their contribution to revenue.
2. Use age-group patterns to test targeted bundles and loyalty offers; avoid assuming gender alone explains spending.
3. Investigate the September sales dip and prepare inventory ahead of stronger months.
4. Encourage multi-unit purchases through bundles and quantity-based offers.

## Screenshots

![Sales by category](screenshots/sales_by_category.png)

![Quantity by category](screenshots/quantity_by_category.png)

![Top 10 category and price-point combinations](screenshots/top10_items.png)

![Sales by gender](screenshots/sales_by_gender.png)

![Customer age distribution](screenshots/customer_age_distribution.png)

![Monthly sales trend](screenshots/monthly_sales_trend.png)

![Quarterly sales trend](screenshots/quarterly_sales_trend.png)

![Correlation heatmap](screenshots/correlation_heatmap.png)

![Price-point share](screenshots/price_point_share.png)

## Files

- `Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb` – complete EDA notebook with saved outputs.
- `retail_sales_dataset.csv` – source dataset.
- `screenshots/` – charts generated for the analysis.

## How to run

1. Install dependencies: `pip install pandas numpy matplotlib seaborn jupyter`
2. Keep `retail_sales_dataset.csv` in the same folder as the notebook.
3. Run `jupyter notebook`, open the notebook, and select **Run All**.

All analysis uses the included retail dataset.
