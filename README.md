
# Oasis Infobyte Internship Program (OIBSIP)

**Intern:** Poleboina Kavya  
**Track:** Data Analytics  
**Tools:** Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Jupyter Notebook

This repository contains three Data Analytics task projects. Each project includes its notebook, relevant dataset or derived supporting files, a project README, and supporting charts. All three notebooks were executed from clean kernels after review; no notebook execution errors remained.

## Completed tasks

| # | Level / Task | Project | Main techniques |
|---|---|---|---|
| 1 | Level 1, Task 1 | [EDA on Retail Sales](DataAnalytics-L1-EDARetailSales/) | Descriptive statistics, customer demographics, category and price-point analysis, sales trends, correlation analysis |
| 2 | Level 1, Task 3 | [Cleaning Data](DataAnalytics-L1-CleaningData/) | Data-quality assessment, missing-value treatment, duplicate checks, standardization, outlier review, data-type correction |
| 3 | Level 2, Task 2 | [Wine Quality Prediction](DataAnalytics-L2-WineQualityPrediction/) | Data preprocessing, classification, stratified train/test split, cross-validation, model evaluation, feature importance |

## Project summaries

### 1. EDA on Retail Sales

Explores 1,000 transactions, customer demographics, category and price-point performance, monthly and quarterly trends, and numerical correlations. The notebook includes documented findings and business recommendations.

### 2. Cleaning Data – Titanic Dataset

Assesses and cleans the Titanic passenger dataset. The notebook documents missing-value treatment, duplicate checks, text standardization, outlier analysis, data-type correction, and before/after comparisons. The cleaned output is saved as `Titanic_cleaned.csv`.

### 3. Wine Quality Prediction

Builds binary classifiers for red-wine quality using 11 chemical measurements. The notebook compares SVC, SGD Classifier, and Random Forest using a stratified holdout set and cross-validation on training data. Random Forest has the highest test accuracy (0.875) and test F1 for the Good class (0.553), while SVC has the highest mean 5-fold cross-validation F1 (0.515).

## Repository structure

```text
OIBSIP/
├── README.md
├── DataAnalytics-L1-EDARetailSales/
│   ├── Poleboina_Kavya_L1_Task1_EDA_RetailSales.ipynb
│   ├── retail_sales_dataset.csv
│   ├── README.md
│   └── screenshots/
├── DataAnalytics-L1-CleaningData/
│   ├── Poleboina_Kavya_Task3.ipynb
│   ├── Titanic-Dataset.csv
│   ├── Titanic_cleaned.csv
│   ├── README.md
│   └── screenshots/
└── DataAnalytics-L2-WineQualityPrediction/
    ├── Poleboina_Kavya_L2_Task2_WineQuality.ipynb
    ├── winequality-red.csv
    ├── wine_quality_processed.csv
    ├── README.md
    └── screenshots/
```

## Setup and run

Install the libraries used by the projects:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter openpyxl
```

Open the required project folder, start Jupyter Notebook, open its `.ipynb` file, and select **Run All**. The datasets required for the three notebooks are included in this repository.

## Data sources

- Retail Sales: dataset supplied with this project.
- Titanic: Kaggle Titanic passenger dataset.
- Wine Quality: Red Wine Quality dataset from the UCI Machine Learning Repository (Cortez et al., 2009).

Completed as part of the Oasis Infobyte Data Analytics Internship Program.
