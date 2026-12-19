"""Practical 14: University Course Advisory system - recommends electives from interests and skills."""

ELECTIVES = {
    "Machine Learning":       {"interests": {"ai", "data"},          "skills": {"python", "maths"}},
    "Web Development":        {"interests": {"web", "design"},       "skills": {"html", "javascript"}},
    "Cyber Security":         {"interests": {"security", "networks"},"skills": {"networking", "linux"}},
    "Data Visualization":     {"interests": {"data", "design"},      "skills": {"python", "statistics"}},
    "Robotics":               {"interests": {"ai", "hardware"},      "skills": {"electronics", "python"}},
    "Cloud Computing":        {"interests": {"networks", "web"},     "skills": {"linux", "networking"}},
}

def recommend(student, min_score=2):
    scored = []
    for course, req in ELECTIVES.items():
        i = len(student["interests"] & req["interests"])
        s = len(student["skills"] & req["skills"])
        score = 2 * i + s                      # interest weighted double
        if score >= min_score:
            scored.append((score, course, i, s))
    scored.sort(reverse=True)
    return scored

students = [
    {"name": "Amit", "interests": {"ai", "data"},     "skills": {"python", "maths", "statistics"}},
    {"name": "Riya", "interests": {"web", "design"},  "skills": {"html", "javascript"}},
    {"name": "Karan","interests": {"security"},       "skills": {"linux"}},
]
for st in students:
    print(f"Student: {st['name']}  interests={sorted(st['interests'])}  skills={sorted(st['skills'])}")
    recs = recommend(st)
    if not recs: print("   No suitable elective found")
    for score, course, i, s in recs:
        print(f"   -> {course:20s} score={score}  (matching interests={i}, skills={s})")
    print()
