# EDA on Retail Sales
**Oasis Infobyte Internship | Data Analytics | Level 1, Task 1: EDA on Retail Sales**
**Intern:** Poleboina Kavya
## Project Overview
This project performs Exploratory Data Analysis (EDA) on retail sales data to understand sales performance, customer demographics, product-category performance, pricing patterns, and sales trends over time.
The project uses the original retail sales dataset for general business analysis and a supplementary UCI Online Retail dataset for product-level analysis.
The analysis includes data inspection, descriptive statistics, visualizations, customer analysis, category comparisons, and business recommendations.
## Datasets
### 1. Original Retail Sales Dataset
- **File:** `retail_sales_dataset.csv`
- **Records:** 1,000 transactions
- **Columns:** 9
- **Fields:** Transaction ID, Date, Customer ID, Gender, Age, Product Category, Quantity, Price per Unit, Total Amount
- **Purpose:** General retail sales EDA, customer demographics, category performance, and sales trends.
### 2. Supplementary Product-Ranking Dataset
- **Source:** UCI Machine Learning Repository
- **Dataset:** Online Retail
- **Dataset ID:** 352
- **Dataset page:** https://archive.ics.uci.edu/dataset/352/online+retail
- **Loaded columns used for product ranking:** Description, Quantity, and UnitPrice
- **Purpose:** Identify the top 10 best-selling products using actual product descriptions.
The supplementary dataset is analyzed separately. Its results are not combined with the original 1,000-row dataset.
## Objectives
- Understand the structure and quality of the retail sales data.
- Calculate descriptive statistics for important numerical variables.
- Analyze sales performance across product categories.
- Explore customer demographics and purchasing patterns.
- Examine sales trends over time.
- Identify the top 10 best-selling products using product descriptions.
- Present findings through meaningful visualizations.
- Provide practical business recommendations.
## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- `ucimlrepo`
## Analysis Performed
### 1. Data Loading and Inspection
- Imported the required Python libraries.
- Loaded the original retail sales dataset.
- Inspected dataset dimensions, column names, and data types.
- Checked missing values and duplicate records.
### 2. Descriptive Statistics
- Analyzed Age, Quantity, Price per Unit, and Total Amount.
- Calculated mean, median, minimum, maximum, and other summary statistics.
### 3. Product Category Analysis
- Compared sales performance across product categories.
- Examined transaction counts and total sales amounts.
- Visualized category-level purchasing patterns.
### 4. Customer Demographics
- Analyzed customer purchasing patterns by gender.
- Explored age-related purchasing trends.
- Compared customer groups using visualizations.
### 5. Sales Trend Analysis
- Examined sales performance over time.
- Analyzed monthly sales patterns.
- Identified changes in sales activity.
### 6. Top 10 Best-Selling Products
The supplementary UCI Online Retail dataset is used for product-level ranking. Products are grouped by their descriptions and ranked by total positive quantity sold.
The following results are taken from the uploaded notebook's executed output. The ranking excludes the two extreme transaction records with quantities above 10,000 units.
| Rank | Product Description | Total Quantity Sold |
|---:|---|---:|
| 1 | WORLD WAR 2 GLIDERS ASSTD DESIGNS | 55,047 |
| 2 | JUMBO BAG RED RETROSPOT | 48,474 |
| 3 | WHITE HANGING HEART T-LIGHT HOLDER | 37,891 |
| 4 | POPCORN HOLDER | 36,761 |
| 5 | ASSORTED COLOUR BIRD ORNAMENT | 36,461 |
| 6 | PACK OF 72 RETROSPOT CAKE CASES | 36,419 |
| 7 | RABBIT NIGHT LIGHT | 30,788 |
| 8 | MINI PAINT SET VINTAGE | 26,633 |
| 9 | PACK OF 12 LONDON TISSUES | 26,135 |
| 10 | PACK OF 60 PINK PAISLEY CAKE CASES | 24,854 |
**Ranking methodology:**
- Product descriptions are cleaned and blank descriptions are excluded.
- Rows with missing or invalid quantities/prices are excluded.
- Non-positive quantities and non-positive unit prices are excluded.
- Revenue is calculated as `Quantity × UnitPrice`.
- Products are grouped by `Description` and ranked by the sum of positive quantities.
- Total revenue and sales-record counts are retained as supporting measures.
**Data limitation:** The product-level extract used for this analysis does not contain `StockCode` or `InvoiceNo`. Therefore, products are identified by their descriptions, and `Sales_Records` represents transaction rows, not distinct invoices. The full UCI workbook is not bundled because it is approximately 22.6 MB; the repository includes the derived top-10 ranking and supporting outlier summaries so the notebook can run offline. To recompute from source, place `Online Retail.xlsx` or `online_retail.csv` in this project folder and rerun the notebook.
**Outlier treatment:** Two extreme transaction records were identified: `PAPER CRAFT , LITTLE BIRDIE` (80,995 units) and `MEDIUM CERAMIC TOP STORAGE JAR` (74,215 units). Both records were excluded from the product-ranking analysis using a 10,000-unit threshold. This is an analysis-specific filtering rule, not a statistically established outlier boundary.
## Key Findings
- The original dataset provides insights into retail sales performance, customer demographics, and product-category purchasing patterns.
- Category-level analysis helps identify differences in sales volume and revenue.
- Customer demographic analysis helps understand purchasing behavior across customer groups.
- The supplementary UCI dataset enables product-level ranking using actual product descriptions.
- `WORLD WAR 2 GLIDERS ASSTD DESIGNS` ranked first with 55,047 units sold after the documented filtering.
- The top 10 product quantities are shown in the ranking table above.
## Business Recommendations
- Monitor product sales quantities to identify popular products.
- Maintain sufficient inventory for products with consistently high demand.
- Use category-level sales analysis to support inventory and marketing decisions.
- Study customer purchasing patterns to improve targeted promotions.
- Monitor unusual transaction quantities to identify possible data-quality issues.
- Use sales trends to support inventory planning and business decisions.
## Project Structure
```text
DataAnalytics-L1-EDARetailSales/
│
├── Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb
├── retail_sales_dataset.csv
├── top_10_products.csv
├── top_15_product_transactions.csv
├── product_outlier_records.csv
├── product_quantity_summary.csv
├── README.md
│
└── screenshots/
    └── Project output screenshots
```
## Installation and Execution
### Step 1: Install required libraries
```bash
pip install pandas numpy matplotlib seaborn jupyter openpyxl ucimlrepo
```
### Step 2: Open the project folder
```bash
cd DataAnalytics-L1-EDARetailSales
```
### Step 3: Launch Jupyter Notebook
```bash
jupyter notebook
```
### Step 4: Open the notebook
Open `Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb` and run the notebook cells in the required order.
**Note:** An internet connection is required to retrieve the supplementary UCI Online Retail dataset if it is not already available locally.
## Conclusion
This project demonstrates the use of Python-based Exploratory Data Analysis to understand retail sales performance, customer behavior, product categories, and sales trends.
By combining the original retail dataset with a supplementary product-level dataset, the analysis provides both general business insights and a top 10 product ranking based on product descriptions.
The project demonstrates practical skills in data loading, cleaning, analysis, visualization, and interpretation.
