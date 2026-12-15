import numpy as np
import pandas as pd
import streamlit as st
from engine import generate_pulse_receipt

def render_climate_roi_drift():
    st.title("📉 Engine 04: Resilience 36-Month ROI & Climate Regime Drift (PSI)")
    st.caption("Tracks Population Stability Index (PSI) across multi-year rainfall/temperature regime shifts and models 36-month adaptation savings.")

    uploaded = st.file_uploader(
        "Upload Climate Regime CSV (columns: baseline_metric, current_metric)",
        type=["csv"],
    )
    if uploaded is not None:
        df = pd.read_csv(uploaded)
        baseline = df["baseline_metric"].dropna().to_numpy()
        current = df["current_metric"].dropna().to_numpy()
    else:
        baseline = np.random.default_rng(11).normal(18.0, 4.5, 500)
        current = np.random.default_rng(22).normal(21.4, 5.8, 500)

    bins = np.histogram_bin_edges(np.concatenate([baseline, current]), bins=10)
    b_pct = np.clip(np.histogram(baseline, bins=bins)[0] / len(baseline), 1e-4, 1)
    c_pct = np.clip(np.histogram(current, bins=bins)[0] / len(current), 1e-4, 1)
    psi = float(np.sum((c_pct - b_pct) * np.log(c_pct / b_pct)))

    status = (
        "✔ Stable (<0.10)"
        if psi < 0.10
        else ("⚠️ Moderate Regime Shift (0.10–0.25)" if psi < 0.25 else "🚨 Recalibration Required (>=0.25)")
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Climate Distribution PSI", f"{psi:.3f}", status)
    c2.metric("Historical Baseline Mean", f"{np.mean(baseline):.2f}")
    c3.metric("Current Season Mean", f"{np.mean(current):.2f}")

    months = np.arange(1, 37)
    monthly_savings = 1_650_000
    cum_net = months * monthly_savings - 4_500_000
    roi_df = pd.DataFrame({"Month": months, "Cumulative Avoided Loss & Savings (RWF)": cum_net})
    st.line_chart(roi_df.set_index("Month"))
    st.info(f"🛡 TWEVIX PULSE™ Receipt: `{generate_pulse_receipt('TVX-CLIM-PSI', f'psi={psi:.3f}|n={len(current)}')}`")
