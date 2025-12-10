import os
import sqlite3
import joblib
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
import re

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
DB_PATH = os.path.join(BASE_DIR, "sqlite_db.db")

app = Flask(__name__)
CORS(app)

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input_text TEXT NOT NULL,
            predicted_card TEXT NOT NULL,
            probability REAL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def clean_text(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

# Load model once on startup
model = None
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    print("Model not found. Please run train_model.py first.")

@app.route("/api/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400

    cleaned = clean_text(text)
    pred = model.predict([cleaned])[0]

    # Probability via predict_proba if available
    proba = None
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba([cleaned])[0]
        classes = model.classes_
        # Map class to prob
        class_to_prob = {cls: float(p) for cls, p in zip(classes, probs)}
        proba = class_to_prob.get(pred, None)

    # Save to DB with timestamp
    conn = get_db()
    cur = conn.cursor()
    created_at = datetime.utcnow().isoformat() + "Z"
    cur.execute("""
        INSERT INTO predictions (input_text, predicted_card, probability, created_at)
        VALUES (?, ?, ?, ?)
    """, (text, pred, proba, created_at))
    conn.commit()
    conn.close()

    return jsonify({
        "predicted_card": pred,
        "probability": proba,
        "created_at": created_at
    })

@app.route("/api/history", methods=["GET"])
def history():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, input_text, predicted_card, probability, created_at
        FROM predictions
        ORDER BY id DESC
        LIMIT 200
    """)
    rows = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify({"items": rows})

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
