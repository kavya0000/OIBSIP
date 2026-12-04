# EDA on Retail Sales

**Oasis Infobyte Internship | Data Analytics | Level 1, Task 1: EDA on Retail Sales**

**Intern:** Poleboina Kavya

## Project Overview

This project explores 1,000 retail transactions to understand sales performance, customer demographics, category and price-point performance, and sales trends over time. The notebook finishes with four specific business recommendations.

## Dataset

- **File:** `retail_sales_dataset.csv` (1,000 transactions, 9 columns)
- **Fields:** Transaction ID, Date, Customer ID, Gender, Age, Product Category, Quantity, Price per Unit, Total Amount
- **Data quality:** No missing values and no duplicate rows.
- **Date range:** 1 Jan 2023 to 1 Jan 2024. January 2024 has only one day of data, so it is left out of the trend charts.

## Tech Stack

Python, pandas, numpy, matplotlib, seaborn, Jupyter Notebook

## What the Original Notebook Does

| Step | What was done |
|---|---|
| 1. Inspect | Shape, data types, null check, duplicate check |
| 2. Descriptive statistics | Mean, median, mode and standard deviation for Age, Quantity, Price per Unit and Total Amount |
| 3. Product analysis | Revenue by category, top 10 category and price-point combinations, units sold by category |
| 4. Customer demographics | Sales by gender, age distribution, age groups and average spend per age group |
| 5. Time series | Monthly and quarterly sales trends |
| 6. Correlation heatmap | Age, Quantity, Price per Unit and Total Amount |
| 7. Additional insight | Share of transactions vs share of revenue by price point |
| 8. Conclusion | Findings and four actionable business recommendations |

A written observation follows every chart.

## Key Results – Original Retail Dataset

- Total sales: **456,000** from **2,514 units**; average transaction: **456**.
- Electronics (156,905), Clothing (155,580) and Beauty (143,515) earn almost the same revenue.
- Items priced 300 or 500 represent 39.6% of transactions but 88.4% of revenue.
- Men and women spend almost the same per transaction (456.5 vs 455.4).
- Q4 is the strongest quarter (126,190) and Q3 the weakest (96,045).
- May is the best month (53,150) and September the worst (23,620).
- Price per Unit is strongly correlated with Total Amount (0.85); Age has almost no correlation.

## Business Recommendations

1. Prioritise premium (300 and 500) stock and promotion.
2. Target by age, not gender: premium bundles for ages 18–25, loyalty offers for ages 46–55.
3. Address the September slump and stock up before the May, October and December peaks.
4. Encourage multi-unit baskets: average spend rises from 177 (1 unit) to 707 (4 units).

## Supplementary Analysis: Top 10 Individual Products

The original retail sales dataset contains product categories but does not provide individual product names. Therefore, a separate supplementary analysis was performed using the **UCI Online Retail dataset** to identify the top 10 best-selling individual products.

**Supplementary notebook:** `Poleboina_Kavya_L1_Task1_Top10_Products.ipynb`

### Methodology

- Loaded the UCI Online Retail dataset separately.
- Removed duplicate records and rows with missing or blank product descriptions.
- Excluded cancelled invoices and invalid sales records.
- Calculated revenue using Quantity × UnitPrice.
- Grouped products by StockCode and Description.
- Ranked products by total units sold, using revenue as a secondary sorting criterion.
- Presented the top 10 products in a table and horizontal bar chart.

### Key Observations

1. PAPER CRAFT, LITTLE BIRDIE recorded the highest sales volume, with **80,995 units sold**.
2. MEDIUM CERAMIC TOP STORAGE JAR ranked second, with **78,033 units sold**.
3. WORLD WAR 2 GLIDERS ASSTD DESIGNS ranked third, with **54,951 units sold**.
4. PAPER CRAFT, LITTLE BIRDIE generated **£168,469.60** in revenue across one invoice, which warrants investigation as a possible bulk transaction or data-quality anomaly.

### Recommendations

1. Maintain sufficient inventory for high-demand products.
2. Investigate the unusually large PAPER CRAFT, LITTLE BIRDIE invoice and validate its quantity before drawing conclusions about customer demand.
3. Use targeted promotions to improve sales of lower-volume products.

### Supplementary Dataset Source

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository.

[UCI Machine Learning Repository – Online Retail](https://doi.org/10.24432/C5BW33)

**Methodology Note:** The original OIBSIP retail dataset and the UCI Online Retail dataset were analyzed independently. They were not combined because they contain different data structures and information.

## Screenshots

![Sales by category](screenshots/sales_by_category.png)

![Quantity sold by category](screenshots/quantity_by_category.png)

![Top 10 category and price-point combinations by revenue](screenshots/top10_items.png)

*This chart ranks category + price-point combinations in the original OIBSIP dataset; it does not represent individual product names.*

![Top 10 individual products by units sold (UCI Online Retail)](screenshots/top10_individual_products.png)

![Sales by gender](screenshots/sales_by_gender.png)

![Age distribution](screenshots/customer_age_distribution.png)

![Monthly trend](screenshots/monthly_sales_trend.png)

![Quarterly trend](screenshots/quarterly_sales_trend.png)

![Correlation heatmap](screenshots/correlation_heatmap.png)

![Price point share](screenshots/price_point_share.png)

## Files in This Folder

- `Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb` – Original retail sales EDA notebook.
- `Poleboina_Kavya_L1_Task1_Top10_Products.ipynb` – Supplementary individual product analysis.
- `retail_sales_dataset.csv` – Original OIBSIP retail sales dataset.
- `screenshots/` – Original EDA chart images.

## How to Run

1. Install the required libraries:

   `pip install pandas numpy matplotlib seaborn jupyter openpyxl`

2. For the original analysis, keep `retail_sales_dataset.csv` in the same folder as the notebook.
3. For the supplementary individual-product analysis, the source workbook (`Online Retail.xlsx`, approximately 22.6 MB) is intentionally not bundled in this project ZIP. The supplementary notebook now attempts to download it automatically from the official UCI repository when it is missing. If automatic download is unavailable, run `python download_online_retail.py` from this folder, or download the workbook from the [official UCI dataset page](https://archive.ics.uci.edu/dataset/352/online+retail) and place `Online Retail.xlsx` beside the supplementary notebook. In Google Colab, the notebook also offers a file-upload fallback.
4. Install `openpyxl` for reading the Excel workbook: `pip install openpyxl`.
5. Open either notebook using Jupyter Notebook and select **Run All**. The supplementary notebook requires internet access for its automatic download, or the workbook must be supplied manually.

**Dataset citation:** Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33. The dataset is licensed under CC BY 4.0; retain attribution when reusing it.
