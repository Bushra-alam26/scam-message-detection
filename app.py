from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Load trained model and vectorizer if they exist
MODEL_PATH = "naive_bayes_model.pkl"
VECTORIZER_PATH = "vectorizer.pkl"

if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
else:
    # Train the model (only once if model not found)
    data = pd.read_csv("https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv", sep="\t", header=None, names=["label", "message"])
    data["label"] = data["label"].map({"ham": 0, "spam": 1})

    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(data["message"])
    y = data["label"]

    model = MultinomialNB()
    model.fit(X, y)

    # Save model and vectorizer
    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)

@app.route("/predict", methods=["POST"])
def predict():
    content = request.json
    sms = content["sms"]
    vectorized = vectorizer.transform([sms])
    prediction = model.predict(vectorized)[0]
    label = "Scam" if prediction == 1 else "Safe"
    return jsonify({"prediction": label})

if __name__ == "__main__":
    app.run(debug=True)
