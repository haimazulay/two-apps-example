from flask import Flask, render_template_string
import requests
import os

# Backend URL will be injected by docker-compose (http://backend:5000)
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:5000")

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Frontend App</title>
  </head>
  <body>
    <h1>Frontend App</h1>
    <p><strong>Message from backend:</strong> {{ backend_message }}</p>
  </body>
</html>
"""

@app.route("/")
def index():
    try:
        resp = requests.get(f"{BACKEND_URL}/api/message", timeout=3)
        data = resp.json()
        msg = data.get("message", "No 'message' field in response")
    except Exception as e:
        msg = f"Error talking to backend: {e}"
    return render_template_string(TEMPLATE, backend_message=msg)

if __name__ == "__main__":
    # Listen on all interfaces so Docker can expose it
    app.run(host="0.0.0.0", port=5000)
