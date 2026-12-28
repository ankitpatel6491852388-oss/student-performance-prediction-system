"""
Train a Student Performance Prediction model.
Run: python train_model.py
"""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "student_performance.csv"
MODEL_PATH = ROOT / "student_performance_model.joblib"

def main():
    data = pd.read_csv(DATA_PATH)
    features = [
        "study_hours", "attendance", "previous_score",
        "assignments_completed", "sleep_hours"
    ]
    X = data[features]
    y = data["final_score"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    model = RandomForestRegressor(
        n_estimators=200, random_state=42, min_samples_leaf=2
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    joblib.dump(model, MODEL_PATH)

    print("Model training completed.")
    print(f"Mean Absolute Error: {mae:.2f}")
    print(f"R2 Score: {r2:.3f}")
    print(f"Saved model to: {MODEL_PATH}")

if __name__ == "__main__":
    main()
