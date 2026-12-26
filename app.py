from flask import Flask, render_template, request
from main import generate_roadmap

app = Flask(__name__)

resources_by_goal = {
    "python": {
        "notes": [
            "Variables store values.",
            "Loops repeat actions.",
            "Functions organize reusable code."
        ],
        "pdf": "resources/python-notes.pdf",
        "video": "https://www.youtube.com/watch?v=rfscVS0vtbw"
    }
}


@app.route("/", methods=["GET", "POST"])
def home():
    roadmap = None
    resources = {}
    goal = "python"
    level = "beginner"

    if request.method == "POST":
        goal = request.form.get("goal", "python")
        level = request.form.get("level", "beginner")

        roadmap = generate_roadmap(goal, level)
        resources = resources_by_goal.get(goal, {})

    return render_template(
        "index.html",
        roadmap=roadmap,
        goal=goal,
        level=level,
        resources=resources
    )


if __name__ == "__main__":
    app.run()