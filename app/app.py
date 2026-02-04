from flask import Flask
import os

app = Flask(__name__)

VERSION = os.getenv("VERSION", "v2")

@app.route("/")
def home():
    return f"Flask App – {VERSION} – CI/CD Pipeline Active 🚀"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
