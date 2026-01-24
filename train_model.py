import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

# Sample training data (expand this!)
data = {
    "text": [
        "Payment voucher and budget approval",
        "Staff promotion and leave application",
        "Tender award and procurement notice",
        "Court ruling and legal compliance",
        "Student admission and examination results",
        "ICT system maintenance and upgrades",
        "Audit report and financial statements"
    ],
    "category": [
        "Finance",
        "Human Resource",
        "Procurement",
        "Legal",
        "Academic",
        "ICT",
        "Finance"
    ]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(df['text'])
y = df['category']

model = MultinomialNB()
model.fit(X, y)

joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print(" AI Model trained successfully")
