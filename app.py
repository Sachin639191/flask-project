from flask import Flask, request, jsonify
from pymongo import MongoClient
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

client = MongoClient("mongodb+srv://studentadmin:Sachin91@cluster1.ksguvmp.mongodb.net/?appName=Cluster1")

db = client["studentdb"]
collection = db["students"]

@app.route("/")
def home():
    return "Server Running"

@app.route("/submit", methods=["POST"])
def submit():

    try:
        data = request.json

        collection.insert_one({
            "name": data["name"],
            "email": data["email"]
        })

        return jsonify({
            "success": True
        })

    except Exception as e:

        print("ERROR:", e)

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)