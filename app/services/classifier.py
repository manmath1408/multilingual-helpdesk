
import pandas as pd
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# Find the project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Location of our 600-ticket dataset
DATA_FILE = BASE_DIR / "data" / "tickets.csv"


# Load our dataset
def train_classifier():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")

    # Remove rows without message or category
    df = df.dropna(subset=["message", "category"])

    # Convert messages and categories into text
    messages = df["message"].astype(str)
    categories = df["category"].astype(str)

    # Convert text into numerical features
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2)
    )

    X = vectorizer.fit_transform(messages)

    # Create and train the machine learning model
    model = LogisticRegression(max_iter=1000)

    model.fit(X, categories)

    print("Classifier trained successfully!")
    print("Training records:", len(df))
    print("Categories:", sorted(categories.unique()))

    return vectorizer, model


# Train the classifier
vectorizer, model = train_classifier()


# Predict the category of a new ticket
def classify_ticket(message):

    if not message or not message.strip():
        return "Other"

    message_vector = vectorizer.transform([message])

    prediction = model.predict(message_vector)

    return prediction[0]


# Test the classifier
if __name__ == "__main__":

    test_messages = [
        "My payment failed",
        "The application keeps crashing",
        "I cannot login to my account",
        "Someone hacked my account",
        "I have a general question"
    ]

    print("\nTicket Classification Results:\n")

    for message in test_messages:

        category = classify_ticket(message)

        print("Message:", message)
        print("Predicted category:", category)
        print("-" * 40)
