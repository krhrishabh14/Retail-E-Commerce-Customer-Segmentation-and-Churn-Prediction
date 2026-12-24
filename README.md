Open **`README.md`** in VS Code, replace everything inside with the content below, and save with **`Ctrl + S`**.

```markdown
# Retail E-Commerce Customer Segmentation & Churn Prediction

An end-to-end data analytics and machine learning project that cleans raw e-commerce transaction data, performs exploratory data analysis (EDA), segments customers using K-Means clustering, and predicts customer churn with a Random Forest classifier.

## Project Structure

```text
Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction/
├── data/
│   ├── E Commerce Dataset.xlsx      # Raw Excel dataset ("E Comm" sheet)
│   ├── cleaned_ecommerce.csv        # Cleaned dataset (5,630 rows, 20 cols)
│   ├── encoded_ecommerce.csv        # One-hot encoded dataset (5,630 rows, 26 cols)
│   └── segmented_ecommerce.csv      # Dataset with K-Means cluster labels
├── models/
│   └── churn_rf_model.pkl           # Trained Random Forest model artifact
├── notebooks/
│   ├── 01_EDA_and_Preprocessing.ipynb
│   ├── 02_Customer_Segmentation.ipynb
│   └── 03_Churn_Prediction.ipynb
├── src/
│   ├── preprocessing.py             # Automated cleaning & encoding pipeline
│   └── model.py                     # Reproducible training & evaluation script
├── requirements.txt
└── README.md

```

## Workflow

1. **Data Preprocessing (`src/preprocessing.py`)**
* Loaded the `"E Comm"` sheet from `E Commerce Dataset.xlsx` (5,630 records, 20 features).
* Removed duplicates and imputed missing numeric values using column medians.
* Standardized inconsistent category labels (e.g., merging `"Phone"` into `"Mobile Phone"` and `"COD"`/`"CC"` into full payment mode names).
* Generated both `cleaned_ecommerce.csv` (for EDA/clustering) and `encoded_ecommerce.csv` (26 one-hot encoded features for modeling).


2. **Exploratory Data Analysis (`notebooks/01_EDA_and_Preprocessing.ipynb`)**
* Analyzed churn distribution, churn rates across login devices, order categories, payment modes, and complaint status.
* Examined numeric correlations and tenure/satisfaction patterns against churn.


3. **Customer Segmentation (`notebooks/02_Customer_Segmentation.ipynb`)**
* Scaled behavioral features with `StandardScaler`.
* Used the Elbow Method to select `k = 4` clusters for K-Means segmentation and visualized clusters in 2D using PCA.


4. **Churn Prediction (`notebooks/03_Churn_Prediction.ipynb` & `src/model.py`)**
* Performed an 80/20 stratified train/test split (`1,126` test records).
* Trained a class-balanced `RandomForestClassifier` (`n_estimators=200`, `max_depth=12`, `class_weight="balanced"`).
* Exported the trained model to `models/churn_rf_model.pkl` via `joblib`.



## Model Performance

| Metric | Class 0 (Retained) | Class 1 (Churned) | Overall |
| --- | --- | --- | --- |
| **Precision** | 0.99 | 0.87 | — |
| **Recall** | 0.97 | 0.97 | — |
| **F1-Score** | 0.98 | 0.92 | — |
| **Support** | 936 | 190 | 1,126 |
| **Accuracy** | — | — | **0.97** |
| **ROC-AUC** | — | — | **0.9967** |

**Confusion Matrix (`Random Forest`):**

* True Negatives (Retained correctly predicted): `908`
* False Positives (Flagged as churn, stayed): `28`
* False Negatives (Missed churners): `5`
* True Positives (Churners caught): `185` (185 / 190 actual churners)

## Key Business Insights

Top drivers of customer churn identified by feature importance:

1. **Tenure:** Newer customers carry the highest churn risk—early onboarding and retention incentives matter most.
2. **Cashback Amount:** Cashback engagement strongly separates retained customers from churning ones.
3. **Complaints:** Customers who raised a recent complaint are significantly more likely to leave.
4. **Warehouse-to-Home Distance & Days Since Last Order:** Longer delivery distances and growing inactivity signal disengagement.

## How to Run Locally

```bash
# 1. Clone the repository
git clone [https://github.com/krhrishabh14/Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction.git](https://github.com/krhrishabh14/Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction.git)
cd Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction

# 2. Create & activate a virtual environment
python -m venv .venv
.venv\Scripts\activate   # On Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the preprocessing and training pipelines
python src/preprocessing.py
python src/model.py

```

## Tech Stack

* **Language:** Python 3.14
* **Data & Modeling:** `pandas`, `numpy`, `scikit-learn`, `joblib`
* **Visualization:** `matplotlib`, `seaborn`
* **Environment:** Jupyter Notebooks, VS Code, Git/GitHub

```

### Push the Updated README
Run this in your terminal to update GitHub:

```bash
git add README.md
git commit -m "Update README with project workflow, metrics, and business insights"
git push

```
