import streamlit as st
from main import run_pipeline
import os
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500&display=swap');

.stApp { background-color: #1a1410; }

h1 { font-family: 'Bebas Neue', sans-serif !important; font-size: 3.5rem !important; color: #f5f0e8 !important; letter-spacing: 0.02em !important; }

.stTextInput > div > div > input {
    background-color: rgba(245, 240, 232, 0.05) !important;
    border: 1px solid rgba(245, 240, 232, 0.15) !important;
    color: #f5f0e8 !important;
    border-radius: 0 !important;
    padding: 14px 18px !important;
}
.stTextInput > div > div > input:focus {
    border-color: #c8440a !important;
    box-shadow: none !important;
}

.stButton > button {
    background: #c8440a !important;
    color: #f5f0e8 !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 12px 32px !important;
    font-weight: 500 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    transition: background 0.3s !important;
}
.stButton > button:hover { background: #e8a020 !important; }
</style>
""", unsafe_allow_html=True)


st.set_page_config(page_title="AI Podcast Generater", layout="centered")

st.title("🎙 AI Podcast Producer Agent")
st.markdown("Generate a full podcast episode using AI")

topic = st.text_input("Enter Podcast Topic")

if st.button("Generate Episode"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating podcast... Please wait..."):

            script, audio_path = run_pipeline(topic)

        st.success("Episode Created Successfully!")

        # 🎧 AUDIO PLAYER
        if os.path.exists(audio_path):
            st.subheader("🎧 Listen to Episode")
            st.audio(audio_path)

        # 📝 SCRIPT / CAPTIONS
        st.subheader("📝 Episode Script")
        st.text_area("Captions", script, height=400)