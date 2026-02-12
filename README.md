# Breast Cancer Prediction using Machine Learning

**Author:** GUENNA Ikram  
**Supervisor:** Pr. KALLOUBI Fahd  
**Program:** Master S1  

---

## 1. Project Overview

This project focuses on the classification of breast cancer tumors using the Breast Cancer Wisconsin (BRCA) dataset. The objective is to compare multiple machine learning models, evaluate their performance using standard metrics, and analyze their behavior through visualization and experiment tracking.

The project includes supervised learning (classification), unsupervised learning (clustering), dimensionality reduction techniques, experiment tracking with MLflow, and a structured LaTeX report.

---

## 2. Dataset Description

- Dataset: Breast Cancer Wisconsin (Diagnostic)
- Number of samples: 569
- Number of features: 30 numerical features
- Target variable:
  - 0 → Benign
  - 1 → Malignant

This is a slightly imbalanced binary classification problem.

---

## 3. Methodology

### Data Preprocessing
- Data verification
- Feature scaling (Standardization)
- Train/Test split
- Fixed random states for reproducibility

### Supervised Learning Models
- Logistic Regression
- K-Nearest Neighbors (k=3 and k=5)
- Decision Tree
- Support Vector Machine (Linear Kernel)
- Support Vector Machine (RBF Kernel)
- Random Forest
- AdaBoost
- Gradient Boosting
- PyTorch Neural Network (3-layer architecture)

### Unsupervised Learning
- K-Means
- Agglomerative Clustering
- DBSCAN

### Dimensionality Reduction
- PCA (Principal Component Analysis)
- t-SNE
- NMF (Non-negative Matrix Factorization)

### Evaluation Metrics
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Execution time

---

## 4. Experiment Tracking

All experiments were tracked using MLflow, including:
- Model parameters
- Performance metrics
- Training time
- Model comparison

---

## 5. Results Summary

| Metric | Best Model | Performance |
|--------|------------|------------|
| Accuracy | Gradient Boosting | 97.37% |
| F1-Score | Gradient Boosting | 0.9720 |
| ROC-AUC | Gradient Boosting | 0.9973 |
| Average Accuracy (All Models) | - | > 93% |

Most classification models achieved performance above 95% accuracy.

---

## 6. Project Structure

The project generates 8 high-resolution visualizations (300 DPI), including:

* Confusion matrices
* ROC curves
* Model comparison plots
* Clustering visualizations
* Dimensionality reduction projections

These figures are automatically generated when running the notebook.

---

## 7. Project Structure

```
├── BRCA_ML_Project.ipynb      Main notebook 
├── data/brca.csv              Dataset
├── reports/
│   └── figures/               Generated visualizations
├── requirements.txt
├── START_HERE.txt
├── SUMMARY.txt
├── .gitignore
└── README.md

```
## 8. How to Run the Project
Follow the steps below to reproduce the experiments.
### 1. Install Dependencies
Make sure Python 3.9+ is installed, then run:

pip install -r requirements.txt

Step 1 – Install Dependencies
pip install -r requirements.txt

Step 2 – Run the Notebook
jupyter notebook BRCA_ML_Project.ipynb
This generates:
reports/RAPPORT_FINAL.txt
reports/figures/ (8 PNG files)
mlruns/ directory (MLflow tracking data)

Step 3 – Launch MLflow
mlflow ui
Open:
http://localhost:5000

```

## 9. Key Contributions

* Implementation of 10 supervised learning models
* Integration of PyTorch neural network
* Comparison between multiple classifiers
* Inclusion of clustering and dimensionality reduction
* Experiment tracking with MLflow
* Automatic generation of visual reports
* Structured academic LaTeX documentation
* Reproducible and well-documented code

---

## 10. Conclusion

This project demonstrates a comparative study of multiple machine learning techniques applied to breast cancer diagnosis. The results confirm that ensemble methods such as Gradient Boosting and Random Forest achieve the best predictive performance on this dataset.


