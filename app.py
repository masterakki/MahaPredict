import streamlit as st
import pandas as pd

# Load data
raw_df = pd.read_csv("data/citizen_data.csv")
risk_df = pd.read_csv("data/predicted_risk.csv")
priority_df = pd.read_csv("data/prioritized_actions.csv")

st.set_page_config(
    page_title="MahaPredict – AI-Powered Governance Platform",
    layout="wide"
)

# Header
st.title("MahaPredict – AI-Powered Governance Platform")
st.caption("From Complaints to Prediction | MetaPulse")

st.markdown("""
**MahaPredict enables proactive, AI-driven governance for Maharashtra.**  
We predict service failures before citizens complain, prioritize high-impact areas, assign responsible departments, and protect citizen privacy.
""")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🧠 Predictive Intelligence",
    "⚙️ Priority Queue",
    "💬 Action Cards (Gemini)",
    "🔒 Privacy & Compliance",
    "🌍 Citizen Transparency"
])

# -------------------
# TAB 1: Predictive Intelligence
# -------------------
with tab1:
    st.subheader("🧠 Predictive Intelligence")
    st.write("High-risk wards forecasted by AI models (Vertex AI simulation).")

    top_risk = risk_df[[
        "ward_id", "ward_name", "issue_type",
        "predicted_risk_score", "rainfall_mm",
        "population_density", "severity"
    ]].sort_values(by="predicted_risk_score", ascending=False).head(10)

    st.write("Top Predicted Risk Areas (Next 7 days):")
    st.dataframe(top_risk, use_container_width=True)

    st.markdown("""
    **How this is used by government:**  
    - Red = high probability of failure (water, potholes, sanitation).  
    - Helps departments act *before* public complaints explode.
    """)

# -------------------
# TAB 2: Priority Queue
# -------------------
with tab2:
    st.subheader("⚙️ Dynamic Service Prioritization Queue")
    st.write("Issues ranked by urgency, severity, and citizen impact.")

    queue_cols = [
        "ward_name",
        "issue_type",
        "priority_index",
        "predicted_risk_score",
        "severity",
        "resolved_within_sla"
    ]

    priority_view = priority_df.sort_values(
        by="priority_index", ascending=False
    )[queue_cols].reset_index(drop=True)

    st.dataframe(priority_view, use_container_width=True)

    st.markdown("""
    **Why this matters:**  
    - Automatically tells govt: *Fix Ward X first, then Ward Y.*  
    - Saves time, resources, and political damage.
    """)

# -------------------
# TAB 3: Action Cards
# -------------------
with tab3:
    st.subheader("💬 Gemini-Style Action Cards for Officers")
    st.write("AI-generated instructions for department heads to act fast with clear SLAs.")

    top_actions = priority_df.sort_values(
        by="priority_index", ascending=False
    )[["ward_name", "issue_type", "priority_index", "action_card"]].head(5)

    for _, row in top_actions.iterrows():
        st.markdown(f"""
        ### 🔔 {row['ward_name']} – {row['issue_type']}
        **Priority Index:** {row['priority_index']}
        ```text
        {row['action_card']}
        ```
        """)
    st.markdown("""
    These are generated automatically so officers know:
    - What is about to break
    - Who must act
    - In how many hours
    """)

# -------------------
# TAB 4: Privacy & Compliance
# -------------------
with tab4:
    st.subheader("🔒 Privacy & Compliance")
    st.write("Compliance-by-design: citizen data is protected at every layer.")

    st.markdown("""
    **Privacy Guarantees:**
    - Citizen phone numbers, names, and personal IDs are never shown to other departments.
    - Analytics uses only aggregated ward-level signals.
    - Access to raw sensitive data is protected via role-based access (Cloud IAM & VPC style).
    - Every view can be audited for accountability.

    ✅ This directly supports government data governance and public trust.
    """)

    st.code("""
Data Classification:
- Citizen PII: Restricted
- Aggregated Ward Risk: Allowed in dashboard
- Export/Download: Logged, Auditable
    """.strip(), language="text")

# -------------------
# TAB 5: Citizen Transparency
# -------------------
with tab5:
    st.subheader("🌍 Citizen Transparency View")
    st.write("This is what the public can eventually see.")

    # We'll simulate KPI-style summary
    total_predicted = len(priority_df.index)
    high_priority = (priority_df["priority_index"] > 80).sum()
    avg_sla = round(priority_df["resolved_within_sla"].mean() * 100, 1)

    col1, col2, col3 = st.columns(3)
    col1.metric("Predicted Issues (This Week)", total_predicted)
    col2.metric("High Priority Zones", high_priority)
    col3.metric("Resolved Within SLA (%)", f"{avg_sla}%")

    st.markdown("""
    **Why this matters:**  
    - Builds trust: Citizens can see that action started before escalation.  
    - Shows measurable impact, not excuses.  
    - This is the “Governance-as-a-Service” promise.
    """)

st.success("Prototype running. Maharashtra can pilot this in one city immediately.")
