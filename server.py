from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "IoT Server Running"

@app.route("/data", methods=["POST"])
def data():
    content = request.json
    print("Received:", content)
    return "Data received"

app.run(host="0.0.0.0", port=5000)