# Retail E-Commerce Customer Segmentation and Churn Prediction

Identify distinct customer groups from purchasing behavior and predict customers at high risk of churning using data analysis and machine learning.

## Overview

This repository contains an end-to-end workflow covering exploratory data analysis (EDA), customer segmentation, and churn prediction—including a Random Forest pipeline—structured for reproducibility across notebooks, source modules, and saved artifacts.

## Repository Structure

```text
.
├── .vscode/          # Editor / workspace configuration
├── data/             # Raw and/or processed datasets
├── models/           # Saved / serialized ML models and artifacts
├── notebooks/        # EDA, segmentation, and churn prediction notebooks
├── src/              # Reusable Python scripts and pipeline modules
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation

```

## Tech Stack

* **Jupyter Notebook** (99.5%)
* **Python** (0.5%)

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

1. **Exploratory Data Analysis (`notebooks/`)**: Inspect transaction distributions, missing values, customer tenure, and purchasing patterns.
2. **Customer Segmentation (`notebooks/`, `src/`)**: Group customers into actionable behavioral segments (e.g., RFM-style or clustering workflows).
3. **Churn Prediction (`notebooks/`, `src/`, `models/`)**: Train, evaluate, and persist classification models (such as Random Forest) to flag high-risk accounts.

## Author

* **Hrishabh Kumar** ([@krhrishabh14](https://github.com/krhrishabh14))

```

If you want me to tailor the metrics, dataset source, or exact script/notebook names, paste the contents of `requirements.txt` or your notebook titles and I can update it.

```
