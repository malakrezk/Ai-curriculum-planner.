# AI Curriculum Planner

A prototype academic advisor that models a curriculum as a prerequisite graph and uses Q-learning to score course choices for simulated students. Built for the 48 Hours AI Advisor Challenge.

## How it works

1. **Curriculum graph:** nine courses and their prerequisites, modelled as a directed graph with NetworkX.
2. **Student simulation:** 100 generated profiles with completed courses, grades, GPA, term and interests.
3. **Q-learning simulation:** samples sets of up to three eligible courses and updates a Q-table from the reward.

| Element | Definition |
|:--|:--|
| State | Completed courses, GPA, term and interests |
| Action | A set of up to three eligible courses |
| Reward | Favors courses that match interests or unlock later courses, with a bonus for a GPA above 3.0; penalizes ineligible or repeated courses |

The student data is randomly generated and the simulation runs for 10 episodes, so this demonstrates the approach rather than a trained advisor.

## Run it

```bash
pip install networkx matplotlib
python ai_curriculum_planner.py
```

The script writes `curriculum_graph.png`, `sample_students.json` and `q_table.json`.

## Files

| File | Description |
|:--|:--|
| `ai_curriculum_planner.py` | Graph, student simulation and Q-learning |
| `sample_students.json` | Generated student profiles |
| `q_table.json` | Saved Q-values |
| `AI curriculum planner report.pdf` | Project report |
