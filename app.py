from flask import Flask, render_template, request, jsonify
from extract_data import get_profile_data
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

app = Flask(__name__)

def extract_features(profile):
    return np.array([[
        profile['profile_pic'],
        profile['nums/length username'],
        profile['fullname words'],
        profile['nums/length fullname'],
        profile['name==username'],
        profile['description length'],
        profile['external url'],
        profile['private'],
        profile['posts'],
        profile['followers'],
        profile['following']
    ]])


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    try:
        username = request.form['username']

        profile = get_profile_data(username)

        features = extract_features(profile)

        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)
        confidence = round(max(probability[0]) * 100, 2)

        result = "Fake Profile" if prediction == 1 else "Real Profile"

        return render_template(
            "index.html",
            prediction=result,
            confidence=confidence,
            username=username
        )

    except Exception as e:
        return render_template("index.html", prediction=str(e))


@app.route("/api", methods=["POST"])
def api():
    try:
        data = request.json
        username = data['username']

        profile = get_profile_data(username)
        features = extract_features(profile)

        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)

        return jsonify({
            "username": username,
            "prediction": int(prediction),
            "confidence": round(max(probability[0]) * 100, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(debug=True)