
import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from app.services.language_detector import detect_language

DATA_FILE = BASE_DIR / "data" / "tickets.csv"

df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
df = df.dropna(subset=["message", "category", "language"])

# Evaluate language detection
language_results = df.apply(
    lambda row: detect_language(str(row["message"])) == str(row["language"]),
    axis=1
)

print("\nLANGUAGE DETECTION EVALUATION")
print("--------------------------------")
print("Total records:", len(df))
print("Correct detections:", int(language_results.sum()))
print("Accuracy:", round(language_results.mean() * 100, 2), "%")

print("\nAccuracy by language:")
for language in sorted(df["language"].unique()):
    language_df = df[df["language"] == language]
    correct = sum(
        detect_language(str(message)) == language
        for message in language_df["message"]
    )
    accuracy = correct / len(language_df) * 100
    print(f"{language}: {accuracy:.2f}%")

# Evaluate ticket classification on held-out data
X_train, X_test, y_train, y_test = train_test_split(
    df["message"].astype(str),
    df["category"].astype(str),
    test_size=0.20,
    random_state=42,
    stratify=df["category"]
)

vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X_train_vector = vectorizer.fit_transform(X_train)
X_test_vector = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_vector, y_train)

predictions = model.predict(X_test_vector)

print("\nTICKET CLASSIFICATION EVALUATION")
print("--------------------------------")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print(
    "Classification accuracy:",
    round(accuracy_score(y_test, predictions) * 100, 2),
    "%"
)

print("\nDetailed classification report:")
print(classification_report(y_test, predictions, zero_division=0))

# Evaluate classification separately by language
test_languages = df.loc[X_test.index, "language"]

print("\nCLASSIFICATION ACCURACY BY LANGUAGE")
print("--------------------------------")

for language in sorted(test_languages.unique()):
    mask = test_languages == language
    language_accuracy = accuracy_score(
        y_test[mask],
        predictions[mask]
    )
    print(f"{language}: {language_accuracy * 100:.2f}%")
