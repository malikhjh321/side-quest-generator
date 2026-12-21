import uuid
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# DATA STRUCTURES & CONFIGURATION

CATEGORIES = [
    "Study",
    "Fitness",
    "Productivity",
    "Reading",
    "Self-Care"
]

DIFFICULTY_XP = {
    "Easy": 50,
    "Medium": 100,
    "Hard": 200
}

# Baseline quest bank matching categories and durations
PRESET_QUEST_BANK = [
    {"title": "Review 20 Lecture Slides", "category": "Study", "time": 15, "difficulty": "Easy"},
    {"title": "Solve 3 Core Practice Problems", "category": "Study", "time": 30, "difficulty": "Medium"},
    {"title": "Draft Milestone SRS Documentation", "category": "Study", "time": 60, "difficulty": "Hard"},
    
    {"title": "Full-Body Stretch & Posture Reset", "category": "Fitness", "time": 15, "difficulty": "Easy"},
    {"title": "20-Minute Core & Cardio Workout", "category": "Fitness", "time": 30, "difficulty": "Medium"},
    {"title": "45-Minute Jog or Strength Circuit", "category": "Fitness", "time": 45, "difficulty": "Hard"},

    {"title": "Clean Desk & Organize Download Folder", "category": "Productivity", "time": 15, "difficulty": "Easy"},
    {"title": "Plan Weekly Tasks & Inbox Zero", "category": "Productivity", "time": 30, "difficulty": "Medium"},
    {"title": "Complete 1 Backlogged Assignment Task", "category": "Productivity", "time": 60, "difficulty": "Hard"},

    {"title": "Read 1 Research Paper Abstract", "category": "Reading", "time": 15, "difficulty": "Easy"},
    {"title": "Read 1 Chapter & Annotate Key Points", "category": "Reading", "time": 30, "difficulty": "Medium"},
    {"title": "Hydrate, Rest Eyes & Take a Screen Break", "category": "Self-Care", "time": 15, "difficulty": "Easy"}
]

# 2. HELPER FUNCTIONS

def calculate_xp(difficulty: str, time_mins: int) -> int:
    """Calculates XP: Base Difficulty XP + 1 XP per minute."""
    base_xp = DIFFICULTY_XP.get(difficulty, 50)
    time_bonus = int(time_mins)
    return base_xp + time_bonus

# 3. ROUTES / API ENDPOINTS

@app.route("/")
def home():
    """Serve main application page"""
    return render_template(
        "index.html",
        categories=CATEGORIES,
        difficulties=list(DIFFICULTY_XP.keys())
    )

@app.route("/api/generate-quest", methods=["POST"])
def generate_quest():
    """Processe user input and return a structured side quest object."""
    data = request.get_json() or {}

    category = data.get("category", "Study")
    available_time = int(data.get("available_time", 30))
    difficulty = data.get("difficulty", "Medium")
    user_goal = data.get("goal", "").strip()

    # Fallback/Preset lookup based on category and time limit
    matched = None
    for item in PRESET_QUEST_BANK:
        if item["category"].lower() == category.lower() and item["time"] <= available_time:
            matched = item
            break

    # Determine title: custom goal gets priority
    if user_goal:
        quest_title = f"{category} Objective: {user_goal}"
    elif matched:
        quest_title = matched["title"]
    else:
        quest_title = f"Dedicated {available_time}-Minute {category} Sprint"

    # Compute final XP 
    xp = calculate_xp(difficulty, available_time)

    quest_payload = {
        "id": f"QST-{str(uuid.uuid4())[:6].upper()}",
        "title": quest_title,
        "category": category,
        "difficulty": difficulty,
        "time_required": available_time,
        "xp_reward": xp,
        "status": "Active"
    }

    return jsonify({"success": True, "quest": quest_payload})

if __name__ == "__main__":
    print("\n" + "="*50)
    print(" Side Quest Generator Backend (Week 5-6)")
    print(" Running at: http://127.0.0.1:5000")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)