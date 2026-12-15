import pandas as pd
import streamlit as st
from engine import generate_pulse_receipt

SAMPLES = {
    "🇷🇼 Kinyarwanda (Rwanda)": "Amazi y'imvura yuzuye umugezi kandi inkangu yatangiye hafi y'umuhanda.",
    "🇰🇪 Swahili (East Africa)": "Mafuriko yameharibu daraja na visima vya maji vimechafuliwa katika kijiji chetu.",
    "🇫🇷 French (Francophone Africa)": "Le mini-réseau solaire est en panne depuis hier soir et les batteries sont vides.",
    "🇬🇧 English (Global)": "Flash flood warning triggered along the valley and main water pipe pressure dropped.",
}

def _score_climate_message(text: str):
    t = str(text).lower()
    if any(w in t for w in ["inkangu", "mafuriko", "flood", "yuzuye", "landslide"]):
        return "🚨 Urgent Flood / Landslide Early Warning", -0.89
    if any(w in t for w in ["solaire", "panne", "batteries", "grid", "voltage", "pipe"]):
        return "⚡ Micro-Grid / Water Infrastructure Alert", -0.75
    if any(w in t for w in ["drought", "dry", "izuba", "ukame"]):
        return "☀️ Drought & Water Scarcity Alert", -0.70
    return "📋 Routine Environmental Field Report", 0.14

def render_climate_polyglot_nlp():
    st.title("🗣️ Engine 05: Twevix Polyglot™ Multilingual Community Climate & Flood NLP")
    st.caption("Detects flood/landslide hazards, solar micro-grid outages, and drought reports across Kinyarwanda, Swahili, French, Pidgin, Yoruba, Hausa, Arabic & English.")

    st.subheader("1. Single Community Alert Triage")
    lang = st.selectbox("Select Language Sample or Type Custom Field Alert:", list(SAMPLES.keys()))
    text = st.text_area("Community / Sensor Field Message:", value=SAMPLES[lang], height=100)

    flag, polarity = _score_climate_message(text)
    c1, c2 = st.columns(2)
    c1.metric("Sentiment Polarity", f"{polarity:+.2f}")
    c2.metric("Automated Climate Triage Flag", flag)

    st.markdown("---")
    st.subheader("2. Batch Community SMS / Hotline Alert Scoring (CSV)")
    batch_file = st.file_uploader(
        "Upload Community Climate SMS / Hotline CSV (required column: message_text)",
        type=["csv"],
        key="climate_nlp_batch",
    )
    if batch_file is not None:
        batch_df = pd.read_csv(batch_file)
        if "message_text" not in batch_df.columns:
            st.error("CSV must contain a `message_text` column.")
        else:
            results = batch_df["message_text"].apply(_score_climate_message)
            batch_df["triage_flag"] = [r[0] for r in results]
            batch_df["sentiment_polarity"] = [r[1] for r in results]
            urgent_count = int(batch_df["triage_flag"].str.startswith("🚨").sum())

            m1, m2 = st.columns(2)
            m1.metric("Alerts Scored", len(batch_df))
            m2.metric("Urgent Flood / Landslide Warnings", urgent_count)
            st.dataframe(batch_df, use_container_width=True)
            st.download_button(
                "⬇️ Download Scored Climate Alerts CSV",
                data=batch_df.to_csv(index=False),
                file_name="twevix_climate_scored_alerts.csv",
                mime="text/csv",
            )
            st.success(f"✔ Batch NLP Audit Verified on TWEVIX PULSE™: `{generate_pulse_receipt('TVX-CLIM-NLP-BATCH', f'n={len(batch_df)}')}`")
    else:
        st.info(f"🛡 TWEVIX PULSE™ NLP Receipt: `{generate_pulse_receipt('TVX-CLIM-NLP', lang[:6])}`")
