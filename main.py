def generate_roadmap(goal, level):
    roadmaps = {
        "web": {
    "beginner": [
        "Learn HTML",
        "Learn CSS",
        "Learn JavaScript basics",
        "Build a personal website"
    ]
},
"data science": {
    "beginner": [
        "Learn Python basics",
        "Learn NumPy and pandas",
        "Learn data visualization",
        "Analyze a dataset"
    ],
    "intermediate": [
        "Learn statistics",
        "Learn scikit-learn",
        "Train a machine learning model",
        "Evaluate model performance"
    ],
    "advanced": [
        "Study deep learning",
        "Learn neural networks",
        "Build an end-to-end ML project"
    ]
},
        "python": {
            "beginner": [
                "Learn variables and data types",
                "Practice conditions and loops",
                "Learn functions",
                "Build a calculator"
            ],
            "intermediate": [
                "Learn OOP",
                "Practice file handling",
                "Learn exception handling",
                "Build a CLI application"
            ],
            "advanced": [
                "Learn decorators and generators",
                "Study asynchronous programming",
                "Build a larger Python application"
            ]
        }
    }

    return roadmaps.get(goal, {}).get(level, ["Roadmap unavailable"])


goal = input("Enter goal (python/web/data science): ").strip().lower()
level = input("Enter level (beginner/intermediate/advanced): ").strip().lower()

print("\nYour Learning Roadmap")

for number, step in enumerate(generate_roadmap(goal, level), start=1):
    print(f"{number}. {step}")