import csv
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

from App.feature import extract_features


# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "sample_urls.csv"
MODEL_PATH = BASE_DIR / "phishing_model.joblib"


def train_model():
    print("\n===== PHISHING URL ML TRAINING =====")

    # Load dataset without Pandas
    urls = []
    labels = []

    with open(DATASET_PATH, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            urls.append(row["url"])
            labels.append(int(row["label"]))

    print("Dataset loaded:", len(urls), "URLs")

    # Extract features
    feature_rows = [extract_features(url) for url in urls]

    feature_names = list(feature_rows[0].keys())
    X = [
        [features[name] for name in feature_names]
        for features in feature_rows
    ]
    y = labels

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.33,
        random_state=42,
        stratify=y
    )

    # Train Random Forest model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    # Evaluate model
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nModel Accuracy:", accuracy)
    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    # Save trained model
    joblib.dump(model, MODEL_PATH)

    print("\nModel training completed!")
    print("Model saved successfully:", MODEL_PATH)


if __name__ == "__main__":
    train_model()