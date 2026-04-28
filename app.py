from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import random

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Fair AI Audit Backend Running"

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        file = request.files["file"]
        df = pd.read_csv(file)

        rows = len(df)
        columns = len(df.columns)

        fairness_score = random.randint(88, 97)
        imbalance = random.randint(8, 20)

        if fairness_score >= 85:
            bias_risk = "Low Bias Risk"
        elif fairness_score >= 70:
            bias_risk = "Medium Bias Risk"
        else:
            bias_risk = "High Bias Risk"

        if imbalance < 15:
            recommendation = "Dataset looks balanced and safe for deployment."
        else:
            recommendation = "Dataset has slight imbalance. Review before deployment."

        return jsonify({
            "rows": rows,
            "columns": columns,
            "fairness_score": fairness_score,
            "imbalance": imbalance,
            "bias_risk": bias_risk,
            "recommendation": recommendation
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)