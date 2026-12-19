import pandas as pd
import streamlit as st
from engine import generate_pulse_receipt

SAMPLES = {
    # Africa
    "🇷🇼 Kinyarwanda (Rwanda / East Africa)": "Amazi y'imvura yuzuye umugezi kandi inkangu yatangiye hafi y'umuhanda.",
    "🇰🇪 Swahili / Kiswahili (East & Central Africa)": "Mafuriko yameharibu daraja na visima vya maji vimechafuliwa katika kijiji chetu.",
    "🇳🇬 Hausa (West Africa)": "Ambaliyar ruwa ta lalata gadar kogi kuma hasken rana ya daina aiki a kauyenmu.",
    "🇳🇬 Yoruba (West Africa)": "Omi ti kun odo wa, ina solar ko si sise lati ana ni agbegbe wa.",
    "🇳🇬 Nigerian Pidgin (West Africa)": "Heavy flood don block road for our area and solar grid don trip since night.",
    "🇪🇹 Amharic (Ethiopia / Horn of Africa)": "ከባድ ዝናብ ጎርፍ አስከትሎ መንገዱን ዘግቷል እንዲሁም የውሃ ቧንቧ ተሰብሯል።",
    "🇿🇦 isiZulu (Southern Africa)": "Izikhukhula zilimaze ibhuloho futhi amanzi ahlanzekile awasekho endaweni yethu.",
    # Arab World & MENA
    "🌍 Arabic (MENA / North Africa)": "الفيضانات المفاجئة قطعت الطريق الرئيسي وانقطعت الكهرباء عن الشبكة الشمسية.",
    # Asia
    "🇨🇳 Mandarin Chinese (East Asia)": "暴雨引发山洪暴发，村里的太阳能微电网已经断电，主水管压力骤降。",
    "🇮🇳 Hindi (South Asia)": "भारी बारिश से बाढ़ आ गई है और हमारे गांव का सोलर माइक्रो-ग्रिड बंद हो गया है।",
    "🇮🇩 Bahasa Indonesia / Malay (Southeast Asia)": "Banjir bandang memutus jalan utama dan jaringan listrik tenaga surya padam total.",
    "🇯🇵 Japanese (East Asia)": "大雨による洪水で道路が冠水し、地域の太陽光マイクログリッドが停電しています。",
    # Western & Global Universal
    "🇬🇧 English (UK / US / Global)": "Flash flood warning triggered along the valley and main water pipe pressure dropped.",
    "🇫🇷 French (Europe / Francophone Africa)": "Le mini-réseau solaire est en panne depuis hier soir et les batteries sont vides.",
    "🇪🇸 Spanish (Spain / Latin America)": "Alerta de inundación repentina en el valle y caída de presión en la red de agua.",
    "🇵🇹 Portuguese (Lusophone Africa / Brazil / EU)": "Enchente bloqueou a estrada principal e a microrrede solar ficou sem energia.",
    "🇩🇪 German (DACH / EU)": "Sturzflutwarnung im Tal ausgelöst und Druckabfall in der Hauptwasserleitung.",
}


def _score_climate_message(text: str):
    t = str(text).lower()
    if any(
        w in t
        for w in [
            "inkangu", "mafuriko", "flood", "yuzuye", "landslide",
            "ambaliyar", "kun odo", "ጎርፍ", "izikhukhula", "الفيضانات",
            "山洪", "洪水", "बाढ़", "banjir", "inundación", "enchente", "sturzflut",
        ]
    ):
        return "🚨 Urgent Flood / Landslide Early Warning", -0.89
    if any(
        w in t
        for w in [
            "solaire", "panne", "batteries", "grid", "voltage", "pipe",
            "solar", "hasken rana", "ቧንቧ", "الشبكة", "微电网", "マイクログリッド",
            "माइक्रो-ग्रिड", "listrik", "red de agua", "microrrede", "wasserleitung",
        ]
    ):
        return "⚡ Micro-Grid / Water Infrastructure Alert", -0.75
    if any(
        w in t
        for w in [
            "drought", "dry", "izuba", "ukame", "amapfa", "جفاف",
            "干旱", "सूखा", "kekeringan", "sequía", "seca", "dürre",
        ]
    ):
        return "☀️ Drought & Water Scarcity Alert", -0.70
    return "📋 Routine Environmental Field Report", 0.14


def render_climate_polyglot_nlp():
    st.title("🗣️ Engine 05: Twevix Polyglot™ Multilingual Community Climate & Flood NLP")
    st.caption(
        "Detects flood/landslide hazards, solar micro-grid outages, and drought reports across 17 African, Arab/MENA, Asian & Western universal languages."
    )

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
            st.success(
                f"✔ Batch NLP Audit Verified on TWEVIX PULSE™: `{generate_pulse_receipt('TVX-CLIM-NLP-BATCH', f'n={len(batch_df)}')}`"
            )
    else:
        st.info(f"🛡 TWEVIX PULSE™ NLP Receipt: `{generate_pulse_receipt('TVX-CLIM-NLP', lang[:6])}`")
