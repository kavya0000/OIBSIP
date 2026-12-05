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
- **Fields:** Transaction ID, Date, Customer ID, Gender, Age, Product Category, Quantity, Price per Unit, Total Amount.
- **Purpose:** General retail sales EDA, customer demographics, category performance, and sales trends.

### 2. Supplementary Product-Ranking Dataset

- **Source:** UCI Machine Learning Repository
- **Dataset:** Online Retail
- **Dataset ID:** 352
- **Dataset page:** https://archive.ics.uci.edu/dataset/352/online+retail
- **Loaded columns:** Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country.
- **Purpose:** Identify the top 10 best-selling products using actual product descriptions.

The supplementary dataset is analyzed separately. Its results are not combined with the original 1,000-row dataset.

## Objectives

1. Understand the structure and quality of the retail sales data.
2. Calculate descriptive statistics for important numerical variables.
3. Analyze sales performance across product categories.
4. Explore customer demographics and purchasing patterns.
5. Examine sales trends over time.
6. Identify the top 10 best-selling products using product descriptions.
7. Present findings through meaningful visualizations.
8. Provide practical business recommendations.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- ucimlrepo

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

The supplementary UCI Online Retail dataset is used for product-level ranking.

- Product descriptions are used to identify individual products.
- Products are grouped by `Description`.
- Products are ranked by total positive units sold.
- Total revenue and sales-record counts are included as supporting measures.
- Non-positive quantities and invalid prices are excluded.
- Two extreme transaction records with quantities above 10,000 units are excluded from this ranking.

**Important data limitation:** The loaded supplementary dataset does not contain `StockCode` or `InvoiceNo`. Therefore, products are identified by their descriptions, and the supporting sales-record count represents the number of transaction rows, not distinct invoices.

**Outlier treatment:** Two records with quantities of 80,995 and 74,215 units were identified. Both were excluded from the product-ranking analysis using a documented 10,000-unit threshold. This is an analysis-specific filtering rule, not a statistically established outlier boundary.

## Key Findings

- The original dataset provides insights into retail sales performance, customer demographics, and product-category purchasing patterns.
- Category-level analysis helps identify differences in sales volume and revenue.
- Customer demographic analysis helps understand purchasing behavior across customer groups.
- The supplementary UCI dataset enables product-level ranking using actual product descriptions.
- The top 10 products are ranked according to their total positive units sold after the documented filtering.

Refer to the notebook output and charts for the exact product rankings and numerical results.

## Business Recommendations

1. Monitor product sales quantities to identify popular products.
2. Maintain sufficient inventory for products with consistently high demand.
3. Use category-level sales analysis to support inventory and marketing decisions.
4. Study customer purchasing patterns to improve targeted promotions.
5. Monitor unusual transaction quantities to identify possible data-quality issues.
6. Use sales trends to support inventory planning and business decisions.

## Project Structure

```text
DataAnalytics-L1-EDARetailSales/
│
├── Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb
├── retail_sales_dataset.csv
├── README.md
│
└── screenshots/
    └── Project output screenshots
```

## Installation and Execution

### Step 1: Install required libraries

```bash
pip install pandas numpy matplotlib seaborn jupyter ucimlrepo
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

Open:

`Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb`

Run the notebook cells sequentially.

**Note:** An internet connection is required to retrieve the supplementary UCI Online Retail dataset if it is not already available locally.

## Conclusion

This project demonstrates the use of Python-based Exploratory Data Analysis to understand retail sales performance, customer behavior, product categories, and sales trends.

By combining the original retail dataset with a supplementary product-level dataset, the analysis provides both general business insights and a genuine top 10 product ranking based on product descriptions.

The project demonstrates practical skills in data loading, cleaning, analysis, visualization, and interpretation.

---

**Project:** EDA on Retail Sales
**Intern:** Poleboina Kavya
**Organization:** Oasis Infobyte
**Track:** Data Analytics
**Level:** 1 | **Task:** 1
