
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Server läuft!"

@app.route("/score", methods=["POST"])
def score():
    data = request.json
    points = data["points"]
    return jsonify({"result": points * 2})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
