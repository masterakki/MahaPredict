import csv
import random

wards = [
    ("W14", "Ward 14"),
    ("W06", "Ward 6"),
    ("W22", "Ward 22"),
    ("W03", "Ward 3"),
    ("W19", "Ward 19"),
    ("W11", "Ward 11"),
    ("W08", "Ward 8"),
    ("W27", "Ward 27"),
    ("W15", "Ward 15"),
    ("W01", "Ward 1"),
]

issue_types = [
    "Water Leakage",
    "Potholes",
    "Garbage Overflow",
    "Sewage Blockage",
    "Streetlight Failure"
]

severity_levels = ["Low", "Medium", "High"]

rows = []

for _ in range(40):  # generate 40 samples
    ward_id, ward_name = random.choice(wards)
    issue_type = random.choice(issue_types)

    complaints_last_7d = random.randint(5, 60)             # how many times people raised/complained
    rainfall_mm = random.randint(10, 120)                  # mm rain in last few days
    population_density = random.randint(7000, 15000)       # people per sq km
    resolved_within_sla = round(random.uniform(0.4, 0.9), 2)  # % resolved in time historically
    severity = random.choice(severity_levels)

    rows.append([
        ward_id,
        ward_name,
        issue_type,
        complaints_last_7d,
        rainfall_mm,
        population_density,
        resolved_within_sla,
        severity
    ])

with open("data/citizen_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "ward_id",
        "ward_name",
        "issue_type",
        "complaints_last_7d",
        "rainfall_mm",
        "population_density",
        "resolved_within_sla",
        "severity"
    ])
    writer.writerows(rows)

print("✅ Generated data/citizen_data.csv with", len(rows), "rows.")
