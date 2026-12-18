def generate_roadmap(goal, level):
    roadmaps = {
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


goal = input("Enter your goal (python): ").strip().lower()
level = input("Enter level (beginner/intermediate/advanced): ").strip().lower()

print("\nYour Learning Roadmap")

for number, step in enumerate(generate_roadmap(goal, level), start=1):
    print(f"{number}. {step}")