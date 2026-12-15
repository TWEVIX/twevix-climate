import streamlit as st

def render_climate_roi_calculator():
    st.title("💰 Engine 06: Executive Climate Resilience & Energy Loss Calculator")
    sites = st.slider("Monitored Micro-Grids / Water Stations / Watersheds", 1, 50, 8)
    annual_loss_per_site = st.number_input("Baseline Annual Downtime / Flood Loss per Site (RWF)", value=3_500_000, step=250_000)
    loss_reduction_pct = st.slider("Projected Loss & Outage Reduction (%)", 10, 50, 26)

    annual_saved_rwf = sites * annual_loss_per_site * (loss_reduction_pct / 100.0)
    net_after_twevix = annual_saved_rwf - (500_000 + 11 * 200_000)

    c1, c2 = st.columns(2)
    c1.metric("Projected Annual Avoided Climate & Grid Loss", f"+{annual_saved_rwf:,.0f} RWF")
    c2.metric("Year-1 Net Gain After Twevix Climate™", f"+{net_after_twevix:,.0f} RWF")
