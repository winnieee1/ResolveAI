import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load training dataset
DATA_PATH = os.path.join("ml", "train_data.csv")

df = pd.read_csv(DATA_PATH)

# Basic data validation
df = df.dropna(subset=["description", "category"])
df["description"] = df["description"].astype(str).str.strip()
df["category"] = df["category"].astype(str).str.strip()

if df.empty:
    raise ValueError("Training dataset is empty.")

# Split dataset
X = df["description"]
y = df["category"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Build ML pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        )
    )
])

# Train model
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("========== MODEL EVALUATION ==========")
print(f"Accuracy: {accuracy:.2%}")

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
MODEL_PATH = os.path.join("ml", "ticket_classifier.pkl")

joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print(f"Model path: {MODEL_PATH}")
