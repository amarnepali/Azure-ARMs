from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.get("/")
def hello():
    name = os.getenv("NAME", "Azure")
    return f"Hello, {name}! This is running in a container.\n"


if __name__ == "__main__":
    # container apps set the PORT environment variable; default to localhost 8080
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
   