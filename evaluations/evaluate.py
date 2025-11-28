# evaluations/evaluate.py
from sklearn.metrics import classification_report
import pandas as pd
from agents.triage_model import load_model, predict

def run_evaluation(df):
    model = load_model()
    if model is None:
        print("No trained triage model found — train first.")
        return
    if 'category' not in df.columns:
        print("No ground truth labels (category) for evaluation.")
        return
    y_true = df['category'].fillna("general")
    y_pred = predict(model, df['message'].fillna(""))
    print(classification_report(y_true, y_pred))
