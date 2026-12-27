import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient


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


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    payload = request.get_json(silent=True) or request.form
    item_name = payload.get("itemName")
    item_description = payload.get("itemDescription")

    if not item_name or not item_description:
        return jsonify({"error": "itemName and itemDescription are required"}), 400

    mongo_uri = os.environ.get("MONGO_URI")
    if not mongo_uri:
        return jsonify({"error": "MONGO_URI is not configured"}), 503

    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    collection = client.git_workflow.todo_items
    result = collection.insert_one(
        {
            "itemName": item_name,
            "itemDescription": item_description,
        }
    )
    return jsonify({"id": str(result.inserted_id)}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
