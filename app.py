from flask import Flask, render_template, request
from main import generate_roadmap

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    roadmap = None

    if request.method == "POST":
        goal = request.form["goal"]
        level = request.form["level"]
        roadmap = generate_roadmap(goal, level)

    return render_template("index.html", roadmap=roadmap)


if __name__ == "__main__":
    app.run()