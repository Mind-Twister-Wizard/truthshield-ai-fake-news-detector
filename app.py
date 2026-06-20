import json
import os
import sys
from pathlib import Path

from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

try:
    from dotenv import load_dotenv
    load_dotenv(BASE_DIR / ".env")
except Exception:
    pass

from predictor import FakeNewsPredictor

app = Flask(__name__)
predictor = FakeNewsPredictor()


def load_metrics():
    for name in ["metrics.json", "metrics_report.json"]:
        p = BASE_DIR / "models" / name
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    return {}


@app.route("/")
def home():
    return render_template(
        "index.html",
        metrics=load_metrics(),
        model_loaded=predictor.loaded,
        rapidapi_configured=bool(os.getenv("RAPIDAPI_KEY", "").strip()),
    )


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True) if request.is_json else None
    if payload is None:
        payload = request.form
    title = payload.get("title", "")
    text = payload.get("text", "")
    return jsonify(predictor.predict(title, text))


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": predictor.loaded,
        "rapidapi_configured": bool(os.getenv("RAPIDAPI_KEY", "").strip()),
        "model_error": predictor.load_error,
        "version": "free-render-lightweight",
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
