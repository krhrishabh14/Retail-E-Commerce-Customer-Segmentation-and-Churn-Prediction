# Retail E-Commerce Customer Segmentation and Churn Prediction

Identify distinct customer groups from purchasing behavior and predict customers at high risk of churning using data analysis and machine learning.

## Overview

This repository provides an end-to-end machine learning pipeline covering exploratory data analysis (EDA), data preprocessing, customer segmentation, and churn prediction using a serialized Random Forest model (`churn_rf_model.pkl`).

## Repository Structure

```text
.
├── .vscode/
│   └── settings.json
├── data/
│   ├── E Commerce Dataset.xlsx          # Raw dataset
│   ├── cleaned_ecommerce.csv            # Cleaned dataset after preprocessing
│   ├── encoded_ecommerce.csv            # Feature-encoded dataset for modeling
│   └── segmented_ecommerce.csv          # Dataset with customer segment labels
├── models/
│   └── churn_rf_model.pkl               # Trained Random Forest churn prediction model
├── notebooks/
│   ├── 01_EDA_and_Preprocessing.ipynb   # Data exploration, cleaning, and encoding
│   ├── 02_Customer_Segmentation.ipynb   # Customer clustering and segment profiling
│   └── 03_Churn_Prediction.ipynb        # Model training, evaluation, and saving
├── src/
│   ├── model.py                         # Model training and inference script
│   └── preprocessing.py                 # Reusable data preprocessing utilities
├── README.md                            # Project documentation
└── requirements.txt                     # Python dependencies

```

## Getting Started

1. **Clone the repository**
```bash
git clone [https://github.com/krhrishabh14/Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction.git](https://github.com/krhrishabh14/Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction.git)
cd Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction

```


2. **Create and activate a virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

```


3. **Install dependencies**
```bash
pip install -r requirements.txt

```



## Workflow

1. **Exploratory Data Analysis & Preprocessing (`01_EDA_and_Preprocessing.ipynb`)**: Load `E Commerce Dataset.xlsx`, handle missing values and outliers, clean the data (`cleaned_ecommerce.csv`), and encode categorical features (`encoded_ecommerce.csv`).
2. **Customer Segmentation (`02_Customer_Segmentation.ipynb`)**: Group customers into actionable segments based on purchasing behavior and export the labeled dataset (`segmented_ecommerce.csv`).
3. **Churn Prediction (`03_Churn_Prediction.ipynb`)**: Train and evaluate a Random Forest classifier using the prepared data and save the trained model to `models/churn_rf_model.pkl`.
4. **Reusable Modules (`src/`)**: Use `preprocessing.py` and `model.py` for modular data transformation and prediction workflows.

## Author

* **Hrishabh Kumar** ([@krhrishabh14](https://github.com/krhrishabh14))
