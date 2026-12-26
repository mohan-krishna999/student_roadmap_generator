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
                "Learn object-oriented programming",
                "Practice file handling",
                "Learn exception handling",
                "Build a CLI application"
            ],
            "advanced": [
                "Learn decorators and generators",
                "Study asynchronous programming",
                "Build a complete Python application"
            ]
        },

        "web": {
            "beginner": [
                "Learn HTML",
                "Learn CSS",
                "Learn JavaScript basics",
                "Build a personal website"
            ],
            "intermediate": [
                "Learn React",
                "Understand APIs",
                "Learn Flask backend development",
                "Build a full-stack project"
            ],
            "advanced": [
                "Study web application architecture",
                "Learn performance optimization",
                "Build a scalable web application"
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

        "ai engineering": {
            "beginner": [
                "Learn Python fundamentals",
                "Learn basic mathematics and statistics",
                "Understand machine learning",
                "Build a simple prediction model"
            ],
            "intermediate": [
                "Learn neural networks",
                "Practice PyTorch",
                "Understand transformers",
                "Explore Hugging Face models"
            ],
            "advanced": [
                "Learn retrieval-augmented generation (RAG)",
                "Explore LLM fine-tuning",
                "Learn model evaluation",
                "Deploy a full-stack AI application"
            ]
        }
    }

    return roadmaps.get(goal, {}).get(
        level, ["Roadmap unavailable"]
    )