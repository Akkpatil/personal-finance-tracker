# Simple sample trainer to create a "model.pkl". In real project, train on real labeled data.
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pandas as pd

# Sample synthetic dataset
data = [
    ("Salary monthly", "Income"),
    ("Freelance payment", "Income"),
    ("Starbucks latte", "Dining"),
    ("McDonald's", "Dining"),
    ("Uber ride", "Transport"),
    ("Gas station", "Transport"),
    ("Walmart groceries", "Groceries"),
    ("Grocery store", "Groceries"),
    ("Spotify subscription", "Entertainment"),
    ("Netflix", "Entertainment"),
]
df = pd.DataFrame(data, columns=["text", "label"])

vec = TfidfVectorizer(ngram_range=(1,2), max_features=2000)
X = vec.fit_transform(df["text"])
clf = LogisticRegression(max_iter=1000)
clf.fit(X, df["label"])
joblib.dump({"vec": vec, "clf": clf}, "model.pkl")
print("Saved model.pkl")
