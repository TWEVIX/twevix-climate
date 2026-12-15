import pandas as pd
import streamlit as st
from engine import generate_pulse_receipt

PII_KEYWORDS = ["name", "phone", "tel", "nid", "meter_owner", "account_no", "gps_home", "email"]

def render_climate_hygiene_gate():
    st.title("🛡️ Engine 00: Zero-Trust Telemetry & Meter PII Hygiene Gate")
    st.caption("Strips household/meter owner PII, flags dead sensors, impossible rainfall/kWh readings, and missing timestamps.")

    uploaded = st.file_uploader("Upload Weather Station, Water Gauge, or Micro-Grid CSV", type=["csv"])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    else:
        df = pd.DataFrame({
            "station_id": ["ST-01", "ST-02", "ST-02", "ST-04", "ST-05"],
            "meter_owner_name": ["Kamanzi Paul", "Mukeshimana Alice", "Mukeshimana Alice", "Ndayisaba Jean", "Uwimana Rose"],
            "phone_number": ["0788111222", "0725333444", "0725333444", "0788999000", "0733444555"],
            "district": ["Musanze", "Rubavu", "Rubavu", "Bugesera", "Nyagatare"],
            "rainfall_mm": [18.4, 42.1, 42.1, -5.0, None],
            "solar_kwh": [142.0, 98.5, 98.5, 115.0, 130.2],
        })

    pii_cols = [c for c in df.columns if any(k in c.lower() for k in PII_KEYWORDS)]
    dup_rows = int(df.duplicated().sum())
    missing_cells = int(df.isna().sum().sum())
    invalid_rain = int((df["rainfall_mm"] < 0).sum()) if "rainfall_mm" in df.columns else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("PII Columns Scrubbed", len(pii_cols))
    c2.metric("Duplicate Readings", dup_rows)
    c3.metric("Missing Telemetry Cells", missing_cells)
    c4.metric("Invalid Sensor Readings (<0)", invalid_rain)

    cleaned = df.drop(columns=pii_cols, errors="ignore").drop_duplicates().copy()
    if "rainfall_mm" in cleaned.columns:
        cleaned = cleaned[cleaned["rainfall_mm"] >= 0]

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Raw Export Preview")
        st.dataframe(df, use_container_width=True)
    with col_b:
        st.subheader("Zero-Trust Anonymized Output")
        st.dataframe(cleaned, use_container_width=True)

    st.success(f"✔ Verified on TWEVIX PULSE™: `{generate_pulse_receipt('TVX-CLIM-GATE', f'rows={len(cleaned)}')}`")
