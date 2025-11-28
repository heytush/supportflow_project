# agents/triage_model.py
import pickle
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_PATH = "agents/triage_baseline.pkl"

def train_and_save(df, text_col='message', label_col='category'):
    # simple TF-IDF + LogisticRegression baseline
    X = df[text_col].fillna("")
    y = df[label_col].fillna("general")
    pipe = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=5000, ngram_range=(1,2))),
        ('clf', LogisticRegression(max_iter=1000))
    ])
    pipe.fit(X, y)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(pipe, f)
    return pipe

def load_model():
    try:
        with open(MODEL_PATH, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return None

def predict(pipe, texts):
    return pipe.predict(texts)
