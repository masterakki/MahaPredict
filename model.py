import pandas as pd
import numpy as np

def generate_risk_score(row):
    # Weighted risk factors
    complaints_weight = 0.4
    rainfall_weight = 0.3
    density_weight = 0.2
    severity_weight = 0.1

    # Severity mapping
    severity_map = {"Low": 0.3, "Medium": 0.6, "High": 1.0}

    # Normalized values
    complaints_norm = row["complaints_last_7d"] / 60
    rainfall_norm = row["rainfall_mm"] / 120
    density_norm = row["population_density"] / 15000
    severity_norm = severity_map.get(row["severity"], 0.5)

    # Risk score formula (0–100)
    risk_score = (
        complaints_weight * complaints_norm +
        rainfall_weight * rainfall_norm +
        density_weight * density_norm +
        severity_weight * severity_norm
    ) * 100

    return round(risk_score, 2)

def main():
    df = pd.read_csv("data/citizen_data.csv")

    # Generate risk score for each row
    df["predicted_risk_score"] = df.apply(generate_risk_score, axis=1)

    # Sort by risk
    df_sorted = df.sort_values(by="predicted_risk_score", ascending=False)

    # Save new file
    df_sorted.to_csv("data/predicted_risk.csv", index=False)

    print("✅ Generated data/predicted_risk.csv")
    print(df_sorted.head(10))  # show top 10 for quick check

if __name__ == "__main__":
    main()
