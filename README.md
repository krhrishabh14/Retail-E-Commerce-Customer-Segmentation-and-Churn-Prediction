# Retail E-Commerce Customer Segmentation and Churn Prediction

**Objective:** Identify distinct customer groups based on purchasing behavior and build a predictive model to flag customers at high risk of churning.

---

## 📌 Project Overview
Customer retention is a primary growth driver in e-commerce. Using a dataset of **5,630 e-commerce customers** across **20 behavioral, transactional, and demographic features**, this project segments shoppers into distinct personas and builds machine learning classification models to identify accounts at high risk of churning (`Churn = 1`).

---

## 📂 Dataset Summary (`E_Commerce_Dataset.xlsx`)
* **Total Records:** 5,630 customers (`CustomerID` 50001–55630)
* **Target Variable:** `Churn` (`1` = Churned, `0` = Retained)

| Feature | Type | Description |
| :--- | :--- | :--- |
| `CustomerID` | ID | Unique customer identifier |
| `Churn` | Target | Churn flag (`1` = Churned, `0` = Retained) |
| `Tenure` | Numerical | Tenure of customer in the organization (months) |
| `PreferredLoginDevice` | Categorical | Preferred login device (`Mobile Phone`, `Phone`, `Computer`) |
| `CityTier` | Categorical | City tier (`1`, `2`, `3`) |
| `WarehouseToHome` | Numerical | Distance between warehouse and customer's home |
| `PreferredPaymentMode` | Categorical | Preferred payment method (`Debit Card`, `Credit Card`, `CC`, `UPI`, `E wallet`, `COD`, `Cash on Delivery`) |
| `Gender` | Categorical | Gender of customer (`Male`, `Female`) |
| `HourSpendOnApp` | Numerical | Hours spent on mobile app or website |
| `NumberOfDeviceRegistered` | Numerical | Total number of devices registered to the customer |
| `PreferedOrderCat` | Categorical | Preferred order category in the last month (`Laptop & Accessory`, `Mobile`, `Mobile Phone`, `Fashion`, `Grocery`, `Others`) |
| `SatisfactionScore` | Ordinal | Customer satisfaction score on service (`1`–`5`) |
| `MaritalStatus` | Categorical | Marital status (`Single`, `Married`, `Divorced`) |
| `NumberOfAddress` | Numerical | Total number of addresses added by the customer |
| `Complain` | Binary | Whether any complaint was raised in the last month (`1` = Yes, `0` = No) |
| `OrderAmountHikeFromlastYear` | Numerical | Percentage increase in order amount from last year |
| `CouponUsed` | Numerical | Total number of coupons used in the last month |
| `OrderCount` | Numerical | Total number of orders placed in the last month |
| `DaySinceLastOrder` | Numerical | Days since the customer's last order |
| `CashbackAmount` | Numerical | Average cashback received in the last month |

---

## 🚀 Key Features & Workflow
1. **Data Cleaning & Preprocessing:**
   * Standardized inconsistent category labels (e.g., merging `Phone` with `Mobile Phone`, and `CC`/`COD` with `Credit Card`/`Cash on Delivery`).
   * Imputed missing values in `Tenure`, `WarehouseToHome`, `HourSpendOnApp`, `OrderAmountHikeFromlastYear`, `CouponUsed`, `OrderCount`, and `DaySinceLastOrder`.
   * Treated outliers in features such as `WarehouseToHome` and `NumberOfAddress`.
2. **Customer Segmentation (K-Means Clustering):**
   * Scaled behavioral and transactional features (`Tenure`, `OrderCount`, `CashbackAmount`, `DaySinceLastOrder`, `HourSpendOnApp`).
   * Grouped customers into actionable personas (e.g., *High-Value Loyalists*, *New At-Risk Shoppers*, *Discount-Driven Buyers*).
3. **Churn Prediction Modeling:**
   * Handled class imbalance using SMOTE / class-weight adjustments.
   * Trained and evaluated classifiers (Logistic Regression, Random Forest, XGBoost) using ROC-AUC, Recall, and F1-Score to minimize false negatives on churning accounts.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Data Manipulation:** Pandas, NumPy, OpenPyXL
* **Visualization:** Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn, XGBoost, Imbalanced-Learn (SMOTE)
* **Environment:** Jupyter Notebook

---

## 📁 Project Structure
```text
Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction/
├── data/
│   └── E_Commerce_Dataset.xlsx       # Customer dataset & data dictionary
├── notebooks/
│   ├── 01_EDA_and_Preprocessing.ipynb
│   ├── 02_Customer_Segmentation.ipynb
│   └── 03_Churn_Prediction.ipynb
├── src/
│   ├── preprocessing.py              # Data cleaning & label standardization
│   └── model.py                      # Training & evaluation pipelines
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/hrishabh14newstark/Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction.git
   cd Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

---

## 👤 Author
**hrishabh14newstark**  
*GitHub:* [@hrishabh14newstark](https://github.com/hrishabh14newstark)
