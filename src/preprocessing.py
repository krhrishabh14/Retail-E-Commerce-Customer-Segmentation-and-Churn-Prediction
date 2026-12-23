import pandas as pd
import numpy as np
from pathlib import Path


def load_data(filepath: str = "data/E Commerce Dataset.xlsx") -> pd.DataFrame:
    """Load the Excel dataset (uses 'E Comm' sheet if present)."""
    xl = pd.ExcelFile(filepath)
    sheet = "E Comm" if "E Comm" in xl.sheet_names else xl.sheet_names[0]
    return pd.read_excel(filepath, sheet_name=sheet)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize labels, impute missing values, and cap outliers."""
    df = df.copy()

    # 1. Drop CustomerID (not a predictive feature)
    if "CustomerID" in df.columns:
        df.drop(columns=["CustomerID"], inplace=True)

    # 2. Standardize inconsistent categorical labels
    if "PreferredLoginDevice" in df.columns:
        df["PreferredLoginDevice"] = df["PreferredLoginDevice"].replace({
            "Phone": "Mobile Phone"
        })

    if "PreferredPaymentMode" in df.columns:
        df["PreferredPaymentMode"] = df["PreferredPaymentMode"].replace({
            "CC": "Credit Card",
            "COD": "Cash on Delivery"
        })

    if "PreferedOrderCat" in df.columns:
        df["PreferedOrderCat"] = df["PreferedOrderCat"].replace({
            "Mobile": "Mobile Phone"
        })

    # 3. Impute missing numerical values with the median
    num_cols_with_nulls = [
        "Tenure",
        "WarehouseToHome",
        "HourSpendOnApp",
        "OrderAmountHikeFromlastYear",
        "CouponUsed",
        "OrderCount",
        "DaySinceLastOrder",
    ]
    for col in num_cols_with_nulls:
        if col in df.columns and df[col].isnull().sum() > 0:
            df[col] = df[col].fillna(df[col].median())

    # 4. Cap extreme outliers using the IQR method (keeps all 5,630 rows)
    outlier_cols = ["WarehouseToHome", "NumberOfAddress"]
    for col in outlier_cols:
        if col in df.columns:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)
            iqr = q3 - q1
            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr
            df[col] = df[col].clip(lower=lower, upper=upper)

    # 5. Drop any duplicate rows if present
    df.drop_duplicates(inplace=True)
    df.reset_index(drop=True, inplace=True)

    return df


def encode_features(df: pd.DataFrame) -> pd.DataFrame:
    """One-hot encode categorical columns for ML modeling."""
    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    df_encoded = pd.get_dummies(df, columns=cat_cols, drop_first=True, dtype=int)
    return df_encoded


def run_pipeline(
    input_path: str = "data/E Commerce Dataset.xlsx",
    cleaned_out: str = "data/cleaned_ecommerce.csv",
    encoded_out: str = "data/encoded_ecommerce.csv",
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Run the full cleaning pipeline and save both cleaned and encoded CSVs."""
    raw_df = load_data(input_path)
    cleaned_df = clean_data(raw_df)
    encoded_df = encode_features(cleaned_df)

    Path(cleaned_out).parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(cleaned_out, index=False)
    encoded_df.to_csv(encoded_out, index=False)

    print(f"Raw shape:     {raw_df.shape}")
    print(f"Cleaned shape: {cleaned_df.shape} -> saved to {cleaned_out}")
    print(f"Encoded shape: {encoded_df.shape} -> saved to {encoded_out}")
    print(f"Remaining nulls: {cleaned_df.isnull().sum().sum()}")
    return cleaned_df, encoded_df


if __name__ == "__main__":
    run_pipeline()
