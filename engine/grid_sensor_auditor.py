import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import IsolationForest
from engine import generate_pulse_receipt

def render_grid_sensor_auditor():
    st.title("⚡ Engine 02: Sensor Drift, Water-Leak & Micro-Grid Anomaly Auditor")
    st.caption("IsolationForest outlier detection catching solar battery voltage drops, piped water distribution leaks, and weather-station sensor drift.")

    uploaded = st.file_uploader("Upload Micro-Grid & Water Telemetry CSV", type=["csv"])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    else:
        rng = np.random.default_rng(21)
        n = 50
        voltage = rng.normal(48.2, 0.6, n)
        flow_lpm = rng.normal(120.0, 6.0, n)
        panel_temp = rng.normal(34.0, 2.5, n)
        voltage[[6, 22, 44]] = [39.4, 38.8, 40.1]
        flow_lpm[[15, 33]] = [215.0, 230.0]
        df = pd.DataFrame({
            "node_id": [f"NODE-{500+i}" for i in range(n)],
            "battery_voltage_v": np.round(voltage, 1),
            "water_flow_lpm": np.round(flow_lpm, 1),
            "inverter_temp_c": np.round(panel_temp, 1),
        })

    iso = IsolationForest(contamination=0.10, random_state=42)
    df["anomaly_flag"] = np.where(
        iso.fit_predict(df[["battery_voltage_v", "water_flow_lpm", "inverter_temp_c"]]) == -1,
        "🚨 INSPECT",
        "✔ Normal",
    )
    flagged = df[df["anomaly_flag"] == "🚨 INSPECT"].copy()
    flagged["technician_signoff"] = "Pending Field Check"

    c1, c2, c3 = st.columns(3)
    c1.metric("Telemetry Nodes Audited", len(df))
    c2.metric("Anomalies Flagged", len(flagged))
    c3.metric("Min Battery Voltage", f"{df['battery_voltage_v'].min():.1f} V", "Safe Floor: 44.0 V")

    st.subheader("Flagged Infrastructure Exceptions Requiring Technician Sign-Off")
    st.data_editor(flagged, use_container_width=True, key="climate_anomaly_editor")
    st.info(f"🛡 TWEVIX PULSE™ Receipt: `{generate_pulse_receipt('TVX-CLIM-AUD', f'flags={len(flagged)}')}`")
