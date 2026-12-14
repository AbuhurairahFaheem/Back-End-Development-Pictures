from flask import Flask, jsonify

app = Flask(__name__)

PICTURES = [
    {"id": 1, "title": "Mountain Sunrise", "url": "https://example.com/1.jpg"},
    {"id": 2, "title": "City Night", "url": "https://example.com/2.jpg"},
]


@app.get("/health")
def health():
    return jsonify({"status": "OK"}), 200


@app.get("/count")
def count():
    return jsonify({"count": len(PICTURES)}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
