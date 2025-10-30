from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "donations.json"

# Ensure donations file exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_donation", methods=["POST"])
def add_donation():
    name = request.form.get("donor")
    amount = float(request.form.get("amount"))
    message = request.form.get("message")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(DATA_FILE, "r") as f:
        donations = json.load(f)

    new_donation = {
        "Donor": name,
        "Amount": amount,
        "Date": date,
        "Message": message
    }

    donations.append(new_donation)

    with open(DATA_FILE, "w") as f:
        json.dump(donations, f, indent=4)

    return jsonify({"message": "Donation added successfully!"})

@app.route("/get_donations")
def get_donations():
    with open(DATA_FILE, "r") as f:
        donations = json.load(f)
    return jsonify(donations)

if __name__ == "__main__":
    app.run(debug=True)
