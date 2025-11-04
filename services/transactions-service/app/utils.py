import os, joblib
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "ml" / "model.pkl"

def load_model():
    if MODEL_PATH.exists():
        data = joblib.load(MODEL_PATH)
        return data["vec"], data["clf"]
    # Fallback: tiny rule-based
    return None, None

def predict_category(description, vec, clf):
    if vec and clf:
        x = vec.transform([description])
        return clf.predict(x)[0]
    # fallback rules
    desc = description.lower()
    if any(x in desc for x in ["starbuck","cafe","pizza","restaurant","dine"]):
        return "Dining"
    if any(x in desc for x in ["uber","ola","taxi","bus","train","fuel","gas"]):
        return "Transport"
    if any(x in desc for x in ["salary","payroll","salary","freelance","invoice"]):
        return "Income"
    if any(x in desc for x in ["netflix","spotify","hulu","prime"]):
        return "Entertainment"
    if any(x in desc for x in ["walmart","grocer","supermarket","grocery"]):
        return "Groceries"
    return "Uncategorized"
