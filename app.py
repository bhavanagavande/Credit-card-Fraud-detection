import joblib
import pandas as pd
from flask import Flask, Response, jsonify, request

app = Flask(__name__, static_folder="web", static_url_path="")
model = joblib.load("models/fraud_detection_model.pkl")
scaler = joblib.load("models/scaler.pkl")


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/sample")
def sample():
    try:
        data = pd.read_csv("dataset/creditcard.csv")
    except FileNotFoundError:
        return "Put creditcard.csv in the dataset folder first.", 404
    rows = pd.concat([data[data["Class"] == 0].head(45), data[data["Class"] == 1].head(5)])
    headers = {"Content-Disposition": "attachment; filename=sample.csv"}
    return Response(rows.drop(columns="Class").to_csv(index=False), mimetype="text/csv", headers=headers)


@app.post("/predict")
def predict():
    file = request.files.get("file")
    if file is None:
        return jsonify(error="Choose a CSV file."), 400
    try:
        data = pd.read_csv(file)
        X = data[list(model.feature_names_in_)].copy()
        X[["Time", "Amount"]] = scaler.transform(X[["Time", "Amount"]])
        flags = model.predict(X)
        chances = model.predict_proba(X)[:, 1]
    except (KeyError, ValueError):
        return jsonify(error="The CSV needs numeric Time, V1 to V28 and Amount columns."), 400
    frauds = [
        {"row": i + 1, "amount": float(data["Amount"].iloc[i]), "chance": round(float(chances[i]) * 100, 1)}
        for i in range(len(data))
        if flags[i] == 1
    ]
    amount = round(sum(f["amount"] for f in frauds), 2)
    return jsonify(total=len(data), count=len(frauds), amount=amount, frauds=frauds[:100])


if __name__ == "__main__":
    app.run()
