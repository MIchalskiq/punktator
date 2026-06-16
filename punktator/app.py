import os
import sys
import threading
import webbrowser

from flask import Flask, jsonify, render_template, request


def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)


app = Flask(__name__, template_folder=resource_path("templates"))

game_state = {
    "team_a": 0,
    "team_b": 0,
    "team_a_name": "GOSPODARZE",
    "team_b_name": "GOSCIE",
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/admin")
def admin():
    return render_template("admin.html")


@app.route("/display")
def display():
    return render_template("display.html")


@app.route("/api/score", methods=["GET"])
def get_score():
    return jsonify(game_state)


@app.route("/api/update", methods=["POST"])
def update_score():
    data = request.get_json(silent=True) or {}
    team = data.get("team")
    delta = int(data.get("delta", 0))

    if team in ["team_a", "team_b"]:
        game_state[team] = max(0, game_state[team] + delta)

    return jsonify(game_state)


@app.route("/api/reset", methods=["POST"])
def reset_score():
    game_state["team_a"] = 0
    game_state["team_b"] = 0
    return jsonify(game_state)


def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    if os.environ.get("PUNKTATOR_NO_BROWSER") != "1":
        threading.Timer(1.0, open_browser).start()
    app.run(host="0.0.0.0", port=5000, debug=False)
