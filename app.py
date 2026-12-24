from flask import Flask, render_template, request
from main import generate_roadmap

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    roadmap = None
    goal = "python"
    level = "beginner"

    if request.method == "POST":
        goal = request.form.get("goal", "python")
        level = request.form.get("level", "beginner")
        roadmap = generate_roadmap(goal, level)

    return render_template(
        "index.html",
        roadmap=roadmap,
        goal=goal,
        level=level
    )


if __name__ == "__main__":
    app.run()