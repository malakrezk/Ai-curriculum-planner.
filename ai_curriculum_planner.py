import random
import json
from collections import defaultdict
import networkx as nx
import matplotlib.pyplot as plt

# -----------------------------
# PART 1: Curriculum Graph Setup
# -----------------------------

courses = [
    "Math101",
    "CS101",
    "CS102",
    "DataStructures",
    "Algorithms",
    "AI",
    "MachineLearning",
    "Security",
    "DataScience",
]

prerequisites = {
    "CS101": ["Math101"],
    "CS102": ["CS101"],
    "DataStructures": ["CS102"],
    "Algorithms": ["DataStructures"],
    "AI": ["Algorithms"],
    "MachineLearning": ["AI"],
    "Security": ["Algorithms"],
    "DataScience": ["Math101", "Algorithms"],
}

interest_areas = ["AI", "Security", "Data Science"]
grade_scale = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}

# Generate graph
G = nx.DiGraph()
G.add_nodes_from(courses)
for course, pres in prerequisites.items():
    for p in pres:
        G.add_edge(p, course)

# Visualize
plt.figure(figsize=(10, 7))
pos = nx.spring_layout(G, seed=42)
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2000,
    node_color="skyblue",
    font_size=10,
    arrows=True,
)
plt.title("University Curriculum Graph")
plt.savefig("curriculum_graph.png")
plt.close()

# -----------------------------
# PART 1: Generate Students
# -----------------------------


def generate_student(student_id):
    completed = []
    grades = {}
    shuffled = courses.copy()
    random.shuffle(shuffled)
    num = random.randint(3, 7)
    for course in shuffled:
        if all(p in completed for p in prerequisites.get(course, [])):
            completed.append(course)
            grades[course] = random.choice(list(grade_scale.keys()))
            if len(completed) >= num:
                break
    gpa = (
        round(sum(grade_scale[g] for g in grades.values()) / len(grades), 2)
        if grades
        else 0.0
    )
    interests = random.sample(interest_areas, k=random.randint(1, 2))
    return {
        "id": student_id,
        "completed_courses": completed,
        "grades": grades,
        "gpa": gpa,
        "term": random.randint(1, 8),
        "interests": interests,
    }


students = [generate_student(i) for i in range(1, 101)]
with open("sample_students.json", "w") as f:
    json.dump(students, f, indent=2)

# -----------------------------
# PART 2: RL-Based Recommendation (Q-learning Simulation)
# -----------------------------


def is_course_available(course, completed):
    return all(pr in completed for pr in prerequisites.get(course, []))


def compute_reward(student, selected):
    reward = 0
    for course in selected:
        if not is_course_available(course, student["completed_courses"]):
            reward -= 5
        elif course in student["completed_courses"]:
            reward -= 2
        else:
            if any(
                interest.lower() in course.lower() for interest in student["interests"]
            ):
                reward += 2
            if any(course in prerequisites.get(c, []) for c in courses):
                reward += 1
    if student["gpa"] > 3.0:
        reward += 1
    return reward


Q_table = defaultdict(float)
alpha = 0.5
gamma = 0.9

for ep in range(10):
    student = random.choice(students)
    state = (
        tuple(sorted(student["completed_courses"])),
        round(student["gpa"], 1),
        student["term"],
        tuple(sorted(student["interests"])),
    )
    possible_courses = [
        c
        for c in courses
        if is_course_available(c, student["completed_courses"])
        and c not in student["completed_courses"]
    ]
    actions = [
        tuple(random.sample(possible_courses, k=min(3, len(possible_courses))))
        for _ in range(5)
    ]
    action = random.choice(actions)
    reward = compute_reward(student, action)
    Q_table[(state, action)] += alpha * (reward + gamma * 0 - Q_table[(state, action)])

# Save Q-table snapshot
with open("q_table.json", "w") as f:
    json.dump({str(k): v for k, v in Q_table.items()}, f, indent=2)

print("✅ Project Complete: Graph, Students, RL simulation, and Q-table generated.")
