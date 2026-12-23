import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    version = os.getenv("APP_VERSION", "v1")
    title = os.getenv("APP_TITLE", "DevOps K8s CI/CD Demo")
    return f"""
    <html>
      <body style="font-family: sans-serif; text-align: center; padding-top: 60px;">
        <h1>{title}</h1>
        <p>Running version: <strong>{version}</strong></p>
        <p>Status: Healthy</p>
      </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
