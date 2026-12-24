import pandas as pd
import numpy as np

# 1. Load the actual customer dataset from the "E Comm" sheet
df = pd.read_excel("data/E Commerce Dataset.xlsx", sheet_name="E Comm")

print("Initial shape:", df.shape)
print("\nData Types & Non-Null Counts:")
print(df.info())

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 2. Remove duplicate rows
duplicates = df.duplicated().sum()
print(f"\nDuplicate rows found: {duplicates}")
df = df.drop_duplicates().reset_index(drop=True)

# 3. Fill missing numeric values with the median
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].median())

# 4. Standardize text/categorical columns
cat_cols = df.select_dtypes(include=["object", "string"]).columns
for col in cat_cols:
    df[col] = df[col].astype(str).str.strip()

if "PreferredLoginDevice" in df.columns:
    df["PreferredLoginDevice"] = df["PreferredLoginDevice"].replace({
        "Phone": "Mobile Phone"
    })

# Handles both 'PreferedOrderCat' (one r) and 'PreferredOrderCat' (two r's)
order_col = "PreferedOrderCat" if "PreferedOrderCat" in df.columns else "PreferredOrderCat"
if order_col in df.columns:
    df[order_col] = df[order_col].replace({
        "Mobile": "Mobile Phone"
    })

if "PreferredPaymentMode" in df.columns:
    df["PreferredPaymentMode"] = df["PreferredPaymentMode"].replace({
        "COD": "Cash on Delivery",
        "CC": "Credit Card"
    })

# 5. Final sanity check
print("\n--- After Cleaning ---")
print("Final shape:", df.shape)
print("Remaining missing values:", df.isnull().sum().sum())
print("Remaining duplicates:", df.duplicated().sum())

for col in ["PreferredLoginDevice", order_col, "PreferredPaymentMode"]:
    if col in df.columns:
        print(f"{col}: {df[col].unique().tolist()}")

# 6. Save the cleaned dataset
output_path = "data/cleaned_ecommerce.csv"
df.to_csv(output_path, index=False)
print(f"\nSaved cleaned data to {output_path}")
# 7. One-Hot Encode categorical columns for ML modeling
df_encoded = df.copy()

# Drop CustomerID before encoding (it's an identifier, not a predictive feature)
if "CustomerID" in df_encoded.columns:
    df_encoded = df_encoded.drop(columns=["CustomerID"])

# Encode all remaining text/categorical columns into binary 0/1 columns
cat_cols_encode = df_encoded.select_dtypes(include=["object", "string"]).columns.tolist()
df_encoded = pd.get_dummies(df_encoded, columns=cat_cols_encode, drop_first=True, dtype=int)

# Save the encoded dataset
encoded_path = "data/encoded_ecommerce.csv"
df_encoded.to_csv(encoded_path, index=False)

print(f"\nEncoded shape: {df_encoded.shape}")
print(f"Saved encoded data to {encoded_path}")