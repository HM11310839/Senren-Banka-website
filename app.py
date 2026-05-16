from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder=None)

STATIC_FOLDER = "senren"
CKECK_LIST = ['chrar', 'download', 'index', 'movie', 'spec', 'special', 'story']

@app.route("/<path:filename>.html")
def serve_html(filename):
    return send_from_directory(STATIC_FOLDER, f"{filename}.html")

@app.route("/")
def index():
    return send_from_directory(STATIC_FOLDER, "index.html")

@app.route("/<path:path>")
def serve_static(path):
    if path in CKECK_LIST:
        return send_from_directory(STATIC_FOLDER, f"{path}.html")
    return send_from_directory(STATIC_FOLDER, path)

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=5000, debug=True)
    os.system("start 127.0.0.1:5000")