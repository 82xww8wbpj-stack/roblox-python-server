

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Server läuft!"


@app.route("/score", methods=["POST"])
def score():
    data = request.json
    points = data["points"] 
    return jsonify(["result": points * 2])

app.run(host"0.0.0.0", port=10000)
