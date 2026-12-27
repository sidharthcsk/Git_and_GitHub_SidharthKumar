import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template


app = Flask(__name__)
DATA_FILE = Path(__file__).with_name("data.json")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def api():
    with DATA_FILE.open(encoding="utf-8") as json_file:
        return jsonify(json.load(json_file))


@app.route("/todo")
def todo():
    return render_template("todo.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
