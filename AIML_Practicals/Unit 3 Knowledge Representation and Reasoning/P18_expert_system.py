"""Practical 18: Rule-based Expert System for car-trouble diagnosis (IF-THEN production rules, forward chaining + certainty)."""

# Each rule: IF all conditions THEN diagnosis
RULES = [
    ("R1", {"engine_wont_start", "lights_dim"},                         "Battery is discharged"),
    ("R2", {"engine_wont_start", "clicking_sound"},                     "Starter motor / battery terminals faulty"),
    ("R3", {"engine_cranks", "engine_wont_start", "fuel_gauge_empty"},  "Out of fuel"),
    ("R4", {"engine_cranks", "engine_wont_start", "fuel_gauge_ok"},     "Fuel pump or spark plugs faulty"),
    ("R5", {"engine_overheats", "coolant_low"},                         "Coolant leak - check radiator and hoses"),
    ("R6", {"engine_overheats", "coolant_ok"},                          "Thermostat or water pump faulty"),
    ("R7", {"brakes_squeal"},                                           "Brake pads worn out"),
    ("R8", {"steering_pulls_one_side", "uneven_tyre_wear"},             "Wheel alignment needed"),
]

QUESTIONS = ["engine_wont_start", "engine_cranks", "lights_dim", "clicking_sound", "fuel_gauge_empty",
             "fuel_gauge_ok", "engine_overheats", "coolant_low", "coolant_ok", "brakes_squeal",
             "steering_pulls_one_side", "uneven_tyre_wear"]

def diagnose(symptoms, verbose=True):
    results = []
    for rid, conds, conclusion in RULES:
        if conds <= symptoms:
            results.append((rid, conclusion))
            if verbose: print(f"   {rid} fired: IF {sorted(conds)} THEN {conclusion}")
    return results

cases = {
  "Case 1": {"engine_wont_start", "lights_dim"},
  "Case 2": {"engine_wont_start", "engine_cranks", "fuel_gauge_ok"},
  "Case 3": {"engine_overheats", "coolant_low", "brakes_squeal"},
  "Case 4": {"steering_pulls_one_side"},
}
for name, s in cases.items():
    print(f"{name}: symptoms = {sorted(s)}")
    r = diagnose(s)
    print("   Diagnosis:", "; ".join(c for _, c in r) if r else "No rule matched - consult a mechanic")
    print()
