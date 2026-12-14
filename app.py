import os, requests
from flask import Flask, request, jsonify

app = Flask(__name__)
FONNTE_TOKEN = os.environ.get("FONNTE_TOKEN")
TO_NUMBER = os.environ.get("TO_NUMBER", "6283116901295")

@app.route("/", methods=["GET"])
def home():
    return "Bot Trading Fonnte Aktif!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(force=True, silent=True) or {}
    msg = data.get("message") or data.get("text") or str(data)
    r = requests.post(
        "https://api.fonnte.com/send",
        headers={"Authorization": FONNTE_TOKEN},
        data={"target": TO_NUMBER, "message": f"🚨 ALERT TRADING:\n{msg}"}
    )
    print(r.text)
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))