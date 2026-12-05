# Wine Quality Prediction (Red Vinho Verde)

Oasis Infobyte Internship | Data Analytics | Level 2, Task 2: Wine Quality Prediction
Intern: Poleboina Kavya

## Project overview
This project predicts whether a red wine will be rated as **good** by tasters, using only its 11 chemical measurements. The notebook explores the data, explains the class imbalance, groups the quality scores into a binary target, trains Random Forest, SGD and SVC classifiers, compares them, and discusses the model choice in light of false positives and missed good wines.

## Dataset
- File: `winequality-red.csv` (1,599 wines, 11 chemical features + `quality`)
- Source: Red Wine Quality, Cortez et al. (2009), UCI Machine Learning Repository / Kaggle (CC BY 4.0)
- No missing values. 240 duplicate rows (removed before modelling, leaving 1,359 wines).

## Tech stack
Python, pandas, numpy, scikit-learn, matplotlib, seaborn, Jupyter Notebook

## What the notebook does
| Step | What was done |
|---|---|
| 1. Inspect | Shape, dtypes, nulls, duplicates, summary statistics |
| 2. Class distribution | Quality scores run 3 to 8; scores 5 and 6 are 82.5% of wines |
| 3. EDA | Histograms of all features, correlation heatmap, boxplots of the top features by quality |
| 4. Class imbalance | Why accuracy misleads, and how stratification and `class_weight="balanced"` help |
| 5. Feature engineering | Removed 240 duplicates; grouped quality into **Good (7-8) vs Not good (3-6)** and justified the choice |
| 6. Split | 80/20 train/test split with stratification |
| 7. Models | Random Forest, SGD Classifier, SVC (scaling inside a pipeline for SGD and SVC) |
| 8. Evaluation | Accuracy, classification report and confusion matrix for each model |
| 9. Feature importance | Random Forest importances |
| 10. Comparison | Side-by-side table plus 5-fold cross-validation, and a conclusion |

## Results
| Model | Test accuracy | Recall (Good) | Precision (Good) | F1 (Good) | Macro F1 | 5-fold F1 (Good) |
|---|---|---|---|---|---|---|
| Random Forest | 0.875 | 0.568 | 0.538 | 0.553 | 0.740 | 0.480 |
| SVC (RBF) | 0.805 | 0.784 | 0.392 | 0.523 | 0.700 | 0.515 |
| SGD Classifier | 0.717 | 0.865 | 0.308 | 0.454 | 0.631 | 0.444 |

Note: SGD cross-validation scores can vary slightly (about 0.01) across scikit-learn versions (for example 0.444 vs 0.455); this does not change any conclusion.

A baseline that always predicts "Not good" scores 0.864 accuracy, so accuracy alone is not a fair way to rank these models.

## Key findings
- **Cross-validation:** SVC has the highest mean 5-fold training CV F1 (0.515), finding 29 of 37 good wines with 45 false positives.
- **Random Forest** has the highest test accuracy (0.875), test precision (0.538), test F1 (0.553) and macro F1 (0.740). It finds 21 of 37 good wines and produces 18 false positives. It is the only model above the 0.864 majority-class baseline accuracy.
- **SGD has the highest recall (0.865)** and finds 32 of 37 good wines, but also produces 72 false positives and has the lowest precision (0.308).
- Five-fold cross-validation is performed on the training set only, leaving the test set held out.
- **Alcohol, sulphates and volatile acidity matter most.** Higher alcohol and sulphates and lower volatile acidity go with better ratings. Residual sugar barely matters.
- **Why binary:** a 3-class split leaves only about 63 low-quality wines (about 13 in the test set), too few to judge a model fairly.

## Limitations
- The test set has only 37 good wines, so scores are noisy. Five-fold cross-validation is performed on the training set to provide a second view without using the held-out test set.
- Models use mostly default settings. Hyper-parameter tuning and SMOTE are natural next steps.
- Quality is a human opinion, and the data covers one region and red wine only (the red-wine file of the UCI Wine Quality dataset was used).
- The recommended model is SVC for recall-focused use; Random Forest has the best test accuracy and test F1. The choice depends on whether missing good wines or false alarms costs more.

## Screenshots
Class distribution: ![Quality distribution](screenshots/quality_distribution.png)

Correlation heatmap: ![Correlation heatmap](screenshots/correlation_heatmap.png)

Confusion matrices: ![Confusion matrices](screenshots/confusion_matrices.png)

Feature importance: ![Feature importance](screenshots/feature_importance.png)

Top features by quality: ![Top features by quality](screenshots/top_features_by_quality.png)

Feature distributions: ![Feature distributions](screenshots/feature_distributions.png)

Model comparison: ![Model comparison](screenshots/model_comparison.png)

## Files in this folder
- `Poleboina_Kavya_L2_Task2_WineQuality.ipynb`: the full notebook with outputs
- `winequality-red.csv`: raw input data
- `wine_quality_processed.csv`: data after removing duplicates, with the Good / Not good label
- `screenshots/`: chart images

## How to run
1. Install the libraries: `pip install pandas numpy matplotlib seaborn scikit-learn jupyter`
2. Keep `winequality-red.csv` in the same folder as the notebook.
3. Open the notebook with `jupyter notebook` and choose Run All.
