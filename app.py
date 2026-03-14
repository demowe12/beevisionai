import streamlit as st
from audiorecorder import audiorecorder

from models.bee_audio_model import BeeAudioDetector
from models.flower_detection import FlowerDetector
from services.satellite_service import get_ndvi
from services.prediction_service import run_prediction
from services.advanced_ai import yield_prediction, risk_level, ai_recommendations
from utils.image_utils import read_image

st.set_page_config(layout="wide")

st.title("🐝 BeeVision AI — Pollination Intelligence Platform")

st.write(
    "AI system predicting crop pollination using bee acoustics, flower detection, and satellite crop health."
)

audio_model = BeeAudioDetector()
flower_model = FlowerDetector()

bee_score = 0.4
flower_score = 0.4

col1, col2 = st.columns(2)

# ---------------- BEE SOUND DETECTION ----------------

with col1:

    st.header("🐝 Bee Sound Detection")

    audio = audiorecorder("🎤 Record Bee Sound", "⏹ Stop Recording")

    if len(audio) > 0:

        st.audio(audio.export().read())

        with open("temp.wav", "wb") as f:
            audio.export(f, format="wav")

        activity, bee_score = audio_model.predict_bee_activity("temp.wav")

        st.success(activity)

        st.metric("Bee Activity Score", bee_score)


# ---------------- FLOWER DETECTION ----------------

with col2:

    st.header("🌸 Flower Detection")

    image = st.file_uploader("Upload Flower Field Image", type=["jpg", "png", "jpeg"])

    if image:

        img = read_image(image)

        flower_score = flower_model.detect_flowers(img)

        st.image(img, channels="BGR")

        st.metric("Flower Density Score", round(flower_score, 2))


# ---------------- SATELLITE DATA ----------------

st.header("🛰 Satellite Crop Health")

ndvi, health = get_ndvi()

st.metric("NDVI", ndvi)

st.write("Crop Health:", health)


# ---------------- POLLINATION ANALYSIS ----------------

st.header("🌼 Pollination Analysis")

if st.button("Run AI Analysis"):

    status, pollination_score = run_prediction(bee_score, flower_score, ndvi)

    st.success(status)

    st.metric("Pollination Score", pollination_score)

    # Yield prediction
    yield_est = yield_prediction(pollination_score, ndvi)

    st.subheader("🌾 Yield Prediction")

    st.metric("Expected Yield (tons/acre)", yield_est)

    # Risk level
    risk = risk_level(pollination_score)

    st.subheader("⚠ Pollination Risk")

    st.warning(risk)

    # AI recommendations
    st.subheader("🤖 AI Recommendations")

    rec = ai_recommendations(bee_score, flower_score)

    for r in rec:
        st.write("•", r)