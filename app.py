import logging
from flask import Flask, jsonify, request

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/predict", methods=["GET", "POST"])
def predict():
    country = request.args.get("country", "all")
    target_date = request.args.get("date", "2019-08-01")
    logging.info("Prediction requested for country=%s date=%s", country, target_date)
    return jsonify({
        "country": country,
        "date": target_date,
        "predicted_revenue": None,
        "note": "Train model with cs-train data to serve live forecasts."
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
