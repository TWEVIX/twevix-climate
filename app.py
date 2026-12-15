import os
import streamlit as st
from generate_branding import make_climate_assets
from engine.climate_hygiene_gate import render_climate_hygiene_gate
from engine.climate_forecaster import render_climate_forecaster
from engine.grid_sensor_auditor import render_grid_sensor_auditor
from engine.climate_fairness_audit import render_climate_fairness_audit
from engine.climate_roi_drift import render_climate_roi_drift
from engine.climate_polyglot_nlp import render_climate_polyglot_nlp
from engine.climate_roi_calculator import render_climate_roi_calculator
from engine.climate_user_guide import render_climate_user_guide

if not os.path.exists("twevixclimate_logo.png") or not os.path.exists("favicon.png"):
    make_climate_assets()

st.set_page_config(
    page_title="TWEVIX CLIMATE™ | Environmental Telemetry, Resilience & Micro-Grid AI",
    page_icon="favicon.png",
    layout="wide",
)

st.markdown("""
<style>
    [data-testid="stSidebar"] div[role="radiogroup"] { gap: 10px; }
    [data-testid="stSidebar"] div[role="radiogroup"] label {
        align-items: center !important;
        padding: 4px 6px;
        border-radius: 8px;
    }
    [data-testid="stSidebar"] [data-testid="stFormSubmitButton"] button,
    [data-testid="stSidebar"] [data-testid="stFormSubmitButton"] button * {
        color: #0B192C !important;
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.image("twevixclimate_logo.png", width=110)
st.sidebar.title("TWEVIX CLIMATE™")
st.sidebar.caption("By TWEVIX Z LTD • Climate Tech • Micro-Grid • Adaptation AI")

module = st.sidebar.radio(
    "Select Climate Intelligence Module:",
    [
        "0. Zero-Trust Telemetry & Meter PII Hygiene Gate",
        "1. 14-Day Rainfall, Drought & Micro-Grid Forecaster",
        "2. Sensor Drift, Water-Leak & Grid Anomaly Auditor",
        "3. Climate Adaptation & Green-Job Equity Auditor",
        "4. Resilience ROI & Climate Regime Drift (PSI)",
        "5. Multilingual Community Climate & Flood Alert NLP",
        "6. Executive Climate Resilience & Energy Loss Calculator",
        "7. Climate Data Schema, SOPs & Pulse Receipts",
    ],
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🔑 Workspace Access")
workspace_mode = st.sidebar.radio(
    "Workspace Mode",
    ["Public Demo (Synthetic Data)", "Client Diagnostic (Access Code)"],
    label_visibility="collapsed",
)

if workspace_mode == "Public Demo (Synthetic Data)":
    st.session_state["is_paid_client"] = False
    st.session_state["active_client_name"] = "SYNTHETIC_CLIMATE_FIXTURE"
    st.sidebar.info("Public Demo uses synthetic environmental fixtures. File uploads are locked until a Diagnostic Access Code is entered.")
else:
    with st.sidebar.form("access_code_form", clear_on_submit=False):
        col1, col2 = st.columns([2, 1], vertical_alignment="bottom")
        code_input = col1.text_input("Diagnostic Access Code", type="password", placeholder="Enter code")
        submitted = col2.form_submit_button("Enter", use_container_width=True)
    if submitted:
        st.session_state["entered_access_code"] = code_input.strip()
    access_code = st.session_state.get("entered_access_code", "")
    valid_codes = st.secrets.get("DIAGNOSTIC_CODES", {})
    if not access_code or access_code not in valid_codes:
        st.session_state["is_paid_client"] = False
        st.sidebar.warning("Enter a valid Diagnostic Access Code and click Enter, or switch back to Public Demo.")
        st.stop()
    st.session_state["is_paid_client"] = True
    st.session_state["active_client_name"] = valid_codes[access_code]
    st.sidebar.success(f"Unlocked: {valid_codes[access_code]}")

st.sidebar.markdown("---")

_orig_file_uploader = st.file_uploader
_orig_sidebar_uploader = st.sidebar.file_uploader

def _gated_file_uploader(*args, **kwargs):
    if not st.session_state.get("is_paid_client", False):
        st.info("🔒 CSV upload is locked in Public Demo mode. Select **Client Diagnostic (Access Code)** in the sidebar to upload your export.")
        return None
    return _orig_file_uploader(*args, **kwargs)

def _gated_sidebar_uploader(*args, **kwargs):
    if not st.session_state.get("is_paid_client", False):
        st.sidebar.info("🔒 Upload locked in Public Demo mode.")
        return None
    return _orig_sidebar_uploader(*args, **kwargs)

st.file_uploader = _gated_file_uploader
st.sidebar.file_uploader = _gated_sidebar_uploader

st.sidebar.link_button(
    "30-Day Climate Diagnostic (500,000 RWF) →",
    "https://twevix.com",
    type="primary",
    use_container_width=True,
)

if module.startswith("0."):
    render_climate_hygiene_gate()
elif module.startswith("1."):
    render_climate_forecaster()
elif module.startswith("2."):
    render_grid_sensor_auditor()
elif module.startswith("3."):
    render_climate_fairness_audit()
elif module.startswith("4."):
    render_climate_roi_drift()
elif module.startswith("5."):
    render_climate_polyglot_nlp()
elif module.startswith("6."):
    render_climate_roi_calculator()
elif module.startswith("7."):
    render_climate_user_guide()
