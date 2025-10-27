import pandas as pd

def calculate_priority(row):
    # weight importance
    risk_weight = 0.6
    severity_weight = 0.3
    sla_weight = 0.1

    severity_map = {"Low": 0.3, "Medium": 0.6, "High": 1.0}

    risk_norm = row["predicted_risk_score"] / 100
    severity_norm = severity_map.get(row["severity"], 0.5)
    sla_norm = 1 - row["resolved_within_sla"]  # lower SLA -> higher priority

    priority_index = (
        risk_weight * risk_norm +
        severity_weight * severity_norm +
        sla_weight * sla_norm
    ) * 100

    return round(priority_index, 2)

def generate_action_card(row):
    return (
        f"⚠️  {row['issue_type']} predicted risk {row['predicted_risk_score']} in {row['ward_name']}.\n"
        f"Priority Index: {row['priority_index']} | Severity: {row['severity']}.\n"
        f"Suggested Action: Notify {row['issue_type'].split()[0]} Dept within 6 hrs."
    )

def main():
    df = pd.read_csv("data/predicted_risk.csv")

    # calculate priority and add action text
    df["priority_index"] = df.apply(calculate_priority, axis=1)
    df["action_card"] = df.apply(generate_action_card, axis=1)

    df_sorted = df.sort_values(by="priority_index", ascending=False)
    df_sorted.to_csv("data/prioritized_actions.csv", index=False)

    print("✅ Generated data/prioritized_actions.csv")
    print(df_sorted.head(5)[["ward_name","issue_type","priority_index","action_card"]])

if __name__ == "__main__":
    main()
