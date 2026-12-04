# Oasis Infobyte Internship Program (OIBSIP)

**Intern:** Poleboina Kavya  
**Track:** Data Analytics  
**Tools:** Python · pandas · NumPy · Matplotlib · Seaborn · scikit-learn · Jupyter Notebook

This repository contains my Data Analytics projects completed as part of the Oasis Infobyte Internship Program. Each project includes a Jupyter Notebook with documented analysis and observations, a project README, relevant datasets, and chart screenshots.

---

## Projects

| # | Level / Task | Project | Techniques | Key Result |
|---|---|---|---|---|
| 1 | Level 1, Task 1 | [EDA on Retail Sales](DataAnalytics-L1-EDARetailSales/) | Descriptive statistics, time-series trends, demographics, correlation heatmap | Items priced 300 or 500 account for **39.6% of transactions but 88.4% of revenue** |
| 2 | Level 1, Task 3 | [Cleaning Data (Titanic)](DataAnalytics-L1-CleaningData/) | Data quality report, group-median imputation, IQR outlier handling, data type correction | **866 null values reduced to 0**, with every decision documented |
| 3 | Level 2, Task 2 | [Wine Quality Prediction](DataAnalytics-L2-WineQualityPrediction/) | Random Forest, SGD, SVC, stratified split, training-set cross-validation | **SVC has the highest F1 for good wines**; Random Forest is more conservative and is the only model above the 86.4% majority-class baseline accuracy |

---

## Project Summaries

### 1. EDA on Retail Sales

Analysis of 1,000 retail transactions with a total revenue of 456,000. Findings include a revenue split driven by price point rather than category, equal spending by gender, higher average spending among younger customers, and a weak Q3, with September recording the lowest monthly sales. The notebook concludes with four actionable business recommendations.

A supplementary notebook separately analyses the top 10 individual products using the UCI Online Retail dataset.

### 2. Cleaning Data (Titanic)

A documented data-cleaning workflow covering data quality assessment, missing-value handling, duplicate checks, standardisation, IQR-based outlier treatment, data type correction, and a before-and-after summary.

The missing-value strategy includes Age imputation using Pclass and Sex group medians, Embarked imputation using the mode, and Cabin replacement with a missing-value indicator. The cleaned dataset is saved as a CSV file.

### 3. Wine Quality Prediction

Predicts whether a red wine is classified as "good" (quality 7 or 8) or "not good" using 11 chemical measurements.

The project covers class imbalance, removal of 240 duplicate rows, a stratified 80/20 train-test split, three classification algorithms, feature importance analysis, and model comparison using 5-fold cross-validation on the training set only.

SVC has the highest F1 for the Good class in the current evaluation, while Random Forest is more conservative and produces fewer false positives. Alcohol, sulphates, and volatile acidity are among the most important features identified by the Random Forest model.

---

## Repository Structure

```text
OIBSIP/
├── DataAnalytics-L1-EDARetailSales/
│   ├── Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb
│   ├── Poleboina_Kavya_L1_Task1_Top10_Products.ipynb
│   ├── retail_sales_dataset.csv
│   ├── README.md
│   └── screenshots/
│       ├── ... (9 original EDA charts)
│       └── top10_individual_products.png
│
├── DataAnalytics-L1-CleaningData/
│   ├── Poleboina_Kavya_Task3.ipynb
│   ├── Titanic-Dataset.csv
│   ├── Titanic_cleaned.csv
│   ├── README.md
│   └── screenshots/
│       └── (2 cleaning charts)
│
├── DataAnalytics-L2-WineQualityPrediction/
│   ├── Poleboina_Kavya_L2_Task2_WineQuality.ipynb
│   ├── winequality-red.csv
│   ├── wine_quality_processed.csv
│   ├── README.md
│   └── screenshots/
│       └── (7 model and EDA charts)
│
└── README.md
```

---

## How to Run Any Project

### 1. Clone the repository

```bash
git clone https://github.com/kavya0000/OIBSIP.git
cd OIBSIP
```

### 2. Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter openpyxl
```

### 3. Run the Jupyter Notebook

Open the required project folder, start Jupyter Notebook, open the relevant `.ipynb` file, and select **Run All**.

The primary datasets are included in their respective project folders.

**Note:** The supplementary Top 10 Products notebook requires the UCI Online Retail `Online Retail.xlsx` dataset. Download it from the [UCI Machine Learning Repository](https://doi.org/10.24432/C5BW33) and place it in the same folder as the supplementary notebook. Google Colab users can upload the file when prompted.

---

## Datasets and Sources

- **Retail Sales (Main EDA):** Retail transactions dataset containing 1,000 rows, included in this repository.
- **Retail Sales (Supplementary Individual-Product Ranking):** UCI Online Retail dataset. This is downloaded separately because it is a different data source and is not merged with the main retail dataset.
- **Titanic:** Kaggle – "Titanic Dataset" by M Yasser H (CC0 Public Domain).
- **Wine Quality:** Cortez et al. (2009), UCI Machine Learning Repository / Kaggle (CC BY 4.0).

---

## About

Completed as part of the Oasis Infobyte Internship Program.

**GitHub:** [kavya0000](https://github.com/kavya0000)

**Supplementary retail dataset note:** The UCI `Online Retail.xlsx` workbook is not bundled in this ZIP. The supplementary product-analysis notebook attempts to download it from UCI automatically; alternatively, run `download_online_retail.py` in the retail project folder or download it manually from https://archive.ics.uci.edu/dataset/352/online+retail.
