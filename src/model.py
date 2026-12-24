import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix


def train_churn_model(
    data_path: str = "data/encoded_ecommerce.csv",
    model_path: str = "models/churn_rf_model.pkl",
) -> None:
    # 1. Load encoded dataset
    df = pd.read_csv(data_path)
    X = df.drop(columns=["Churn"])
    y = df["Churn"]

    # 2. Stratified 80/20 split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 3. Train Random Forest model
    rf_model = RandomForestClassifier(
        n_estimators=200,
        max_depth=12,
        class_weight="balanced",
        random_state=42,
    )
    rf_model.fit(X_train, y_train)

    # 4. Evaluate performance
    preds = rf_model.predict(X_test)
    probs = rf_model.predict_proba(X_test)[:, 1]

    print("--- Random Forest Churn Model ---")
    print(classification_report(y_test, preds))
    print("ROC-AUC:", round(roc_auc_score(y_test, probs), 4))
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, preds))

    # 5. Save model artifact
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(rf_model, model_path)
    print(f"\nSaved trained model to {model_path}")


if __name__ == "__main__":
    train_churn_model()
