import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import re
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "train_data.csv")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

def clean_text(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def load_data():
    df = pd.read_csv(DATA_PATH, names=["cards", "keywords"])
    # Ensure correct parsing when spaces exist around values
    df["cards"] = df["cards"].str.strip()
    df["keywords"] = df["keywords"].astype(str).apply(clean_text)
    return df

def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1,2), min_df=1)),
        ("clf", LogisticRegression(max_iter=2000, class_weight="balanced"))
    ])

def main():
    df = load_data()
    X = df["keywords"].values
    y = df["cards"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.15, random_state=8888,
    )

    pipe = build_pipeline()
    pipe.fit(X_train, y_train)

    # Quick report printed to console
    y_pred = pipe.predict(X_test)
    print(classification_report(y_test, y_pred, zero_division=0))

    joblib.dump(pipe, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")

if __name__ == "__main__":
    main()
