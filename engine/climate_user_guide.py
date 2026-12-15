import streamlit as st

def render_climate_user_guide():
    st.title("📘 Engine 07: Twevix Climate™ Data Schema, SOPs & Scope Rules")
    st.markdown("""
    ### 1. Required CSV Schema (Zero Raw Household PII)
    - **Strip meter owner full names, national IDs, and personal phone numbers** before upload (or run **Engine 00** first).
    - **Telemetry & Forecast CSV:** `date`, `district`, `rainfall_mm`, `battery_voltage_v`, `water_flow_lpm`, `inverter_temp_c`.
    - **Subgroup Equity CSV:** `household_id` (hashed), `household_head`, `district`, `verified_vulnerable`, `adaptation_grant_approved`.

    ### 2. Commercial Diagnostic Pricing (Rwanda & Global)
    - **30-Day Paid Resilience & Telemetry Diagnostic:** **500,000 RWF** upfront (200,000 RWF credited toward Month 1 if continuing at **200,000 RWF/month**).
    - **Verification Boundary:** Every run issues a cryptographic `TVX-CLIM` SHA-256 receipt verifiable on **TWEVIX PULSE™**.
    """)

    st.subheader("⬇️ Download Standardized CSV Templates")
    col1, col2 = st.columns(2)
    with col1:
        telemetry_csv = (
            "date,district,rainfall_mm,battery_voltage_v,water_flow_lpm,inverter_temp_c\n"
            "2026-12-01,Musanze,18.4,48.3,118.5,33.2\n"
            "2026-12-02,Bugesera,4.1,47.9,122.0,36.8\n"
        )
        st.download_button(
            "Download Telemetry & Micro-Grid CSV Template",
            data=telemetry_csv,
            file_name="twevix_climate_telemetry_template.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with col2:
        equity_csv = (
            "household_id,household_head,district,verified_vulnerable,adaptation_grant_approved\n"
            "HH-3001,Female-Headed,Bugesera,1,1\n"
            "HH-3002,Male-Headed,Kayonza,1,1\n"
        )
        st.download_button(
            "Download Adaptation Equity Audit CSV Template",
            data=equity_csv,
            file_name="twevix_climate_equity_template.csv",
            mime="text/csv",
            use_container_width=True,
        )
