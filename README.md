
# AI Curriculum Planner: Adaptive Academic Advising

🎓 Simulates a smart academic advising system for 100 students using graph-based curriculum modeling and reinforcement learning.

## 🔧 Features

- Curriculum Graph with prerequisites using NetworkX
- Student Simulation: 100 profiles with GPA, courses, interests
- RL-Based Recommendation using Q-learning

## 📁 Files

| File | Description |
|------|-------------|
| ai_curriculum_planner.py | Main script |
| sample_students.json | Generated student data |
| q_table.json | Learned Q-values |
| curriculum_graph.png | Graph visualization |

## 🚀 Run

```bash
pip install networkx matplotlib
python ai_curriculum_planner.py
```

## 🧠 RL Summary

- **State** = (completed_courses, GPA, term_number, interests)
- **Action** = Eligible next-term courses
- **Reward** = GPA boost, interest match, graduation progress
