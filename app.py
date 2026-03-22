"""Docker Best Practices - Cache & Layers Demo Application."""

from flask import Flask, jsonify, render_template

from config import VERSION, PORT, DEBUG
from utils import format_response, get_version

app = Flask(__name__)


@app.route("/")
def index():
    """Serve the welcome page."""
    return render_template("index.html", version=VERSION)


@app.route("/health")
def health():
    """Health check endpoint."""
    return jsonify(format_response("ok", get_version()))


@app.route("/api/info")
def info():
    """Application info endpoint."""
    return jsonify({
        "app": "cache-layers-demo",
        "version": VERSION,
        "description": "Docker Best Practices - Cache & Layers optimization demo",
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=DEBUG)
