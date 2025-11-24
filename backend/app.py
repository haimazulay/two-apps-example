from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/message")
def message():
    # Simple JSON response
    return jsonify({"message": "Hello from BACKEND 👋"})

@app.route("/")
def health():
    return "Backend is OK"

if __name__ == "__main__":
    # Listen on all interfaces so Docker can expose it
    app.run(host="0.0.0.0", port=5000)
