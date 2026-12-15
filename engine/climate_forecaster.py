import numpy as np
import pandas as pd
import streamlit as st
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from engine import generate_pulse_receipt

def render_climate_forecaster():
    st.title("🌦️ Engine 01: 14-Day Rainfall, Flood Risk & Solar Micro-Grid Forecaster")
    st.caption("Holt-Winters seasonal forecasting for watershed rainfall accumulation, reservoir capacity, and rural micro-grid load balancing.")

    uploaded = st.file_uploader("Upload Daily Telemetry CSV (columns: date, rainfall_mm)", type=["csv"])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    else:
        rng = np.random.default_rng(108)
        dates = pd.date_range("2026-10-01", periods=60, freq="D")
        seasonal = 8.5 * np.sin(2 * np.pi * np.arange(60) / 7)
        trend = np.linspace(14.0, 24.5, 60)
        rain = np.maximum(0.0, trend + seasonal + rng.normal(0, 3.2, 60))
        df = pd.DataFrame({"date": dates, "rainfall_mm": np.round(rain, 1)})

    flood_cutoff = st.slider("District Drainage / Flood Alert Cutoff (mm / day)", 15.0, 60.0, 28.0, step=1.0)

    model = ExponentialSmoothing(df["rainfall_mm"], trend="add", seasonal="add", seasonal_periods=7).fit()
    forecast = np.maximum(0.0, model.forecast(14))
    future_dates = pd.date_range(pd.to_datetime(df["date"]).iloc[-1] + pd.Timedelta(days=1), periods=14, freq="D")
    fc_df = pd.DataFrame({
        "date": future_dates,
        "forecast_rainfall_mm": np.round(forecast.values, 1),
        "flood_threshold_mm": flood_cutoff,
        "excess_runoff_mm": np.maximum(0.0, np.round(forecast.values - flood_cutoff, 1)),
    })

    alert_days = int((fc_df["excess_runoff_mm"] > 0).sum())
    peak_mm = float(fc_df["forecast_rainfall_mm"].max())
    cum_14d = float(fc_df["forecast_rainfall_mm"].sum())

    m1, m2, m3 = st.columns(3)
    m1.metric("14-Day Peak Daily Rainfall", f"{peak_mm:.1f} mm")
    m2.metric("Flood / Runoff Alert Days", f"{alert_days} days", "Issue District Alert" if alert_days else "Within Threshold")
    m3.metric("14-Day Cumulative Precipitation", f"{cum_14d:.1f} mm")

    st.line_chart(fc_df.set_index("date")[["forecast_rainfall_mm", "flood_threshold_mm"]])
    st.dataframe(fc_df, use_container_width=True)
    st.info(f"🛡 TWEVIX PULSE™ Receipt: `{generate_pulse_receipt('TVX-CLIM-FC', f'peak={peak_mm:.1f}')}`")
