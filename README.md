# Retail E-Commerce Customer Segmentation and Churn Prediction

**Objective:** Identify distinct customer groups based on purchasing behavior and build a predictive model to flag customers at high risk of churning.

---

## 📌 Project Overview
In the competitive e-commerce landscape, retaining existing customers is just as critical as acquiring new ones. This project leverages **RFM (Recency, Frequency, Monetary) Analysis** and **Unsupervised Clustering** to segment shoppers into actionable personas, followed by **Supervised Machine Learning** to predict customer churn and enable proactive retention strategies.

---

## 🚀 Key Features
* **Exploratory Data Analysis (EDA):** Uncovers purchasing trends, seasonal patterns, and revenue distributions across customer demographics.
* **Customer Segmentation (RFM + K-Means):** Groups customers into distinct tiers (e.g., *Champions*, *Loyal Customers*, *At-Risk*, *Hibernating*) based on transactional behavior.
* **Churn Prediction Modeling:** Trains and evaluates classification models (Logistic Regression, Random Forest, XGBoost) to flag high-risk accounts.
* **Actionable Business Insights:** Translates model outputs into targeted marketing and retention recommendations.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Data Manipulation:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn, XGBoost
* **Environment:** Jupyter Notebook

---

## 📁 Project Structure
```text
Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction/
├── data/                   # Raw and processed e-commerce transaction datasets
├── notebooks/              # Jupyter notebooks for EDA, Segmentation, and Churn Modeling
├── src/                    # Modular Python scripts for preprocessing and model training
├── models/                 # Saved trained models and scalers
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/hrishabh14newstark/Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction.git
   cd Retail-E-Commerce-Customer-Segmentation-and-Churn-Prediction
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the notebooks:**
   ```bash
   jupyter notebook
   ```

---

## 📊 Methodology
1. **Data Cleaning & Feature Engineering:** Handled missing values, removed cancelled orders, and engineered RFM metrics alongside tenure and average order value.
2. **Clustering:** Scaled features using `StandardScaler` and determined optimal clusters using the Elbow Method and Silhouette Score.
3. **Churn Labeling & Classification:** Defined churn thresholds based on inactivity windows, addressed class imbalance, and optimized models using ROC-AUC and F1-Score.

---

## 👤 Author
**hrishabh14newstark**  
*GitHub:* [@hrishabh14newstark](https://github.com/hrishabh14newstark)
