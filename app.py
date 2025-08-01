from flask import Flask, render_template, request
import joblib
import numpy as np
import pandas as pd

app = Flask(__name__)

# 🔓 Load the trained model pipeline
model = joblib.load("insurance_model_pipeline.pkl")

@app.route('/')
def home():
    return render_template("form.html")

@app.route('/predict', methods=["POST"])
def predict():
    if request.method == "POST":
        try:
            # 🌟 Get data from form
            data = {
                "age": int(request.form["age"]),
                "gender": request.form["gender"],
                "bmi": float(request.form["bmi"]),
                "children": int(request.form["children"]),
                "smoker": request.form["smoker"],
                "region": request.form["region"],
                "medical_history": request.form["medical_history"],
                "family_medical_history": request.form["family_medical_history"],
                "exercise_frequency": request.form["exercise_frequency"],
                "occupation": request.form["occupation"],
                "coverage_level": request.form["coverage_level"]
            }

            # 🧠 Create a DataFrame with a single row
            input_df = pd.DataFrame([data])

            # 🔮 Predict using loaded model
            prediction = model.predict(input_df)[0]

            return render_template("form.html", prediction_text=f"Estimated Insurance Premium: ${prediction:,.2f}")

        except Exception as e:
            return render_template("form.html", prediction_text=f"Error: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)
# Running on  http://127.0.0.1:5000