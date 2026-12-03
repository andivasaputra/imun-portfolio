import json
import os
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

DISPATCH_FILE = "dispatches.json"


def save_dispatch_record(record: dict) -> None:
    """Menyimpan pesan masuk dari formulir kontak ke file JSON."""
    records = []
    if os.path.exists(DISPATCH_FILE):
        try:
            with open(DISPATCH_FILE, "r", encoding="utf-8") as f:
                records = json.load(f)
        except (json.JSONDecodeError, IOError):
            records = []

    records.append(record)
    with open(DISPATCH_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/dispatch", methods=["POST"])
def receive_dispatch():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    topic = (data.get("topic") or "").strip()
    message = (data.get("message") or "").strip()

    if not name or not email or not message:
        return jsonify({
            "status": "error",
            "message": "Mohon lengkapi nama, alamat email, dan isi pesan Anda."
        }), 400

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "name": name,
        "email": email,
        "topic": topic,
        "message": message,
    }
    save_dispatch_record(record)

    return jsonify({
        "status": "success",
        "message": f"Terima kasih, {name}. Pesan diplomatik Anda ({topic}) telah diterima oleh server."
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)