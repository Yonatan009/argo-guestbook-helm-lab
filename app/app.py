from flask import Flask, jsonify
import os

app = Flask(__name__)

# English-only comments:
# Simple health endpoint for Kubernetes readiness/liveness probes.
@app.get("/healthz")
def health():
    return jsonify(status="ok")

# Return a dynamic message from ENV (injected via ConfigMap).
@app.get("/")
def index():
    msg = os.environ.get("APP_MESSAGE", "Hello from Guestbook!")
    return f"<h1>{msg}</h1>"

if __name__ == "__main__":
    # Bind to 0.0.0.0 for container
    app.run(host="0.0.0.0", port=8080)

