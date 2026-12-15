import numpy as np
import pandas as pd
import streamlit as st
from engine import generate_pulse_receipt

def render_climate_fairness_audit():
    st.title("⚖️ Engine 03: Climate Adaptation Grant & Green-Job Equity Auditor")
    st.caption("Audits demographic parity and false-negative exclusion across female-headed households, rural districts, and youth green-job applicants.")

    uploaded = st.file_uploader("Upload Adaptation Aid / Green-Job Allocation CSV", type=["csv"])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    else:
        rng = np.random.default_rng(31)
        n = 220
        household_head = rng.choice(["Female-Headed", "Male-Headed"], size=n, p=[0.54, 0.46])
        district = rng.choice(["Bugesera", "Musanze", "Rubavu", "Kayonza"], size=n)
        high_vulnerability = rng.choice([1, 0], size=n, p=[0.72, 0.28])
        prob = np.where(household_head == "Female-Headed", 0.58, 0.81) * high_vulnerability + np.where(high_vulnerability == 0, 0.07, 0.0)
        allocated = (rng.random(n) < prob).astype(int)
        df = pd.DataFrame({
            "household_id": [f"HH-{3000+i}" for i in range(n)],
            "household_head": household_head,
            "district": district,
            "verified_vulnerable": high_vulnerability,
            "adaptation_grant_approved": allocated,
        })

    group_col = st.selectbox("Audit Protected Subgroup Dimension:", ["household_head", "district"])
    rows = []
    for grp, sub in df.groupby(group_col):
        sel_rate = sub["adaptation_grant_approved"].mean()
        vuln = sub[sub["verified_vulnerable"] == 1]
        tpr = vuln["adaptation_grant_approved"].mean() if len(vuln) else 0.0
        rows.append({
            "Subgroup": grp,
            "Households": len(sub),
            "Approval Rate (Demographic Parity)": round(sel_rate, 3),
            "True Positive Rate (Equal Opportunity)": round(tpr, 3),
            "False Negative Exclusion Rate": round(1.0 - tpr, 3),
        })
    res_df = pd.DataFrame(rows)
    di = res_df["Approval Rate (Demographic Parity)"].min() / max(0.001, res_df["Approval Rate (Demographic Parity)"].max())

    c1, c2 = st.columns(2)
    c1.metric("Four-Fifths (80%) Disparate Impact Ratio", f"{di:.2f}", "✔ Pass (>=0.80)" if di >= 0.80 else "🚨 Equity Gap (<0.80)")
    c2.metric("Max Vulnerability Exclusion Gap", f"{(res_df['False Negative Exclusion Rate'].max() - res_df['False Negative Exclusion Rate'].min())*100:.1f}%")

    st.dataframe(res_df, use_container_width=True)
    st.bar_chart(res_df.set_index("Subgroup")[["Approval Rate (Demographic Parity)", "True Positive Rate (Equal Opportunity)"]])
    st.info(f"🛡 TWEVIX PULSE™ Equity Receipt: `{generate_pulse_receipt('TVX-CLIM-FAIR', f'di={di:.2f}')}`")
