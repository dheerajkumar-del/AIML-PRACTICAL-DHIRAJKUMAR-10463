"""Practical 17: Legal Eligibility Checker (voting, driving, employment) - rule-based reasoning (Indian rules)."""

RULES = {
    "Voting":      [("age >= 18",                  lambda p: p["age"] >= 18),
                    ("must be an Indian citizen",  lambda p: p["citizen"]),
                    ("must be registered voter",   lambda p: p["registered"])],
    "Driving (car)":[("age >= 18",                 lambda p: p["age"] >= 18),
                    ("must hold a valid licence",  lambda p: p["licence"])],
    "Driving (learner, 2-wheeler<50cc)": [("age >= 16", lambda p: p["age"] >= 16)],
    "Employment":  [("age >= 18 (14-18 only non-hazardous)", lambda p: p["age"] >= 14),
                    ("hazardous jobs need age >= 18",        lambda p: p["age"] >= 18 or not p.get("hazardous", False)),
                    ("must have valid ID proof",             lambda p: p["id_proof"])],
}

def check(person):
    print(f"\nPerson: {person['name']}  (age {person['age']})")
    for right, conds in RULES.items():
        failed = [d for d, f in conds if not f(person)]
        print(f"  {right:36s}: " + ("ELIGIBLE" if not failed else "NOT eligible -> " + "; ".join(failed)))

people = [
    {"name": "Aarav",  "age": 25, "citizen": True, "registered": True,  "licence": True,  "id_proof": True},
    {"name": "Meera",  "age": 17, "citizen": True, "registered": False, "licence": False, "id_proof": True},
    {"name": "John",   "age": 30, "citizen": False,"registered": False, "licence": True,  "id_proof": True, "hazardous": True},
    {"name": "Tina",   "age": 15, "citizen": True, "registered": False, "licence": False, "id_proof": False, "hazardous": True},
]
for p in people: check(p)
