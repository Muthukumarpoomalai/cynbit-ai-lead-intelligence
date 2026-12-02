
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Train and save the model
def train_model():

    # 1. Load dataset
    df = pd.read_csv("data/customer_enquiries.csv")

    X = df["enquiry_text"]
    y = df["service_category"]

    # 2. Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # 3. TF-IDF
    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )

    X_train_vectorized = vectorizer.fit_transform(X_train)
    X_test_vectorized = vectorizer.transform(X_test)

    # 4. Train model
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_vectorized, y_train)

    # 5. Evaluate
    predictions = model.predict(X_test_vectorized)

    print("Model Accuracy:", accuracy_score(y_test, predictions))
    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    # 6. Save model and vectorizer
    joblib.dump(
        {
            "vectorizer": vectorizer,
            "model": model
        },
        "models/service_classifier.pkl"
    )

    print("\nModel and vectorizer saved successfully!")


# Load saved model for the application
saved = joblib.load("models/service_classifier.pkl")

vectorizer = saved["vectorizer"]
model = saved["model"]


# Train only when this file is executed directly
if __name__ == "__main__":
    train_model()
