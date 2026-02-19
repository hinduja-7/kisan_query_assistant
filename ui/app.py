import streamlit as st
import sys
import os
import speech_recognition as sr
import sounddevice as sd
from gtts import gTTS
from io import BytesIO
from deep_translator import GoogleTranslator

# -----------------------------------
# IMPORT BACKEND SERVICES
# -----------------------------------
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from services.search_query import get_offline_answer, search_top_k
from services.granite_llm import generate_online_answer

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(page_title="Digital Kisan Call Centre 🌾")

st.title("☎️ Digital Kisan Call Centre Query Assistant 🤖")

# -----------------------------------
# SESSION STATE INIT (IMPORTANT)
# -----------------------------------
for key in [
    "offline_audio",
    "online_audio",
    "translated_offline",
    "translated_online",
    "query"
]:
    if key not in st.session_state:
        st.session_state[key] = None

# -----------------------------------
# LANGUAGE MAP
# -----------------------------------
LANG_MAP = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi"
}

# -----------------------------------
# AUDIO FUNCTION (WORKING)
# -----------------------------------
def generate_audio_bytes(text, lang_code):
    audio_buffer = BytesIO()
    tts = gTTS(text=text, lang=lang_code)
    tts.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer.read()

# -----------------------------------
# TRANSLATION
# -----------------------------------
def translate_text(text, target_language):

    if target_language.lower() == "english":
        return text

    codes = {"telugu": "te", "hindi": "hi"}
    target_code = codes.get(target_language.lower(), "en")

    try:
        translator = GoogleTranslator(source="en", target=target_code)
        return translator.translate(text)
    except:
        return text

# -----------------------------------
# SPEECH RECOGNITION
# -----------------------------------
recognizer = sr.Recognizer()

def recognize_speech(language="en"):
    try:
        duration = 5
        sample_rate = 16000

        st.info("🎙️ Listening...")
        audio_data = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16",
        )
        sd.wait()

        audio_bytes = audio_data.tobytes()
        audio = sr.AudioData(audio_bytes, sample_rate, 2)

        text = recognizer.recognize_google(audio, language=language)
        return text

    except:
        st.error("Speech recognition failed.")
        return ""

# -----------------------------------
# LANGUAGE SELECTOR
# -----------------------------------
selected_language = st.selectbox(
    "🌐 Select Language",
    ["English", "Telugu", "Hindi"]
)

lang_code = LANG_MAP[selected_language]

# -----------------------------------
# VOICE INPUT
# -----------------------------------
col1, col2 = st.columns([1, 3])

with col1:
    if st.button("🎙️ Speak"):
        text = recognize_speech(lang_code)
        if text:
            st.session_state.query = text

with col2:
    query = st.text_input(
        "Enter your agricultural question:",
        value=st.session_state.query or ""
    )

# -----------------------------------
# GET ANSWER
# -----------------------------------
if st.button("Get Answer"):

    if query.strip():

        # Reset audio
        st.session_state.offline_audio = None
        st.session_state.online_audio = None

        # OFFLINE ANSWER
        offline_answer = get_offline_answer(query)
        translated_offline = translate_text(
            offline_answer, selected_language
        )

        st.session_state.translated_offline = translated_offline
        st.session_state.offline_lang = selected_language

        # ONLINE ANSWER
        top_results = search_top_k(query, k=3)
        context = " ".join([r["answer"] for r in top_results])

        online_answer = generate_online_answer(query, context)
        translated_online = translate_text(
            online_answer, selected_language
        )

        st.session_state.translated_online = translated_online
        st.session_state.online_lang = selected_language

# -----------------------------------
# OFFLINE DISPLAY + AUDIO
# -----------------------------------
if st.session_state.translated_offline:

    st.subheader("Offline Answer (FAISS Search)")
    st.write(st.session_state.translated_offline)

    if st.button("🔊 Speak Offline Answer"):

        lang_code = LANG_MAP[st.session_state.offline_lang]

        with st.spinner("Generating audio..."):
            st.session_state.offline_audio = generate_audio_bytes(
                st.session_state.translated_offline,
                lang_code
            )

    if st.session_state.offline_audio:
        st.audio(st.session_state.offline_audio, format="audio/mp3")

# -----------------------------------
# ONLINE DISPLAY + AUDIO
# -----------------------------------
if st.session_state.translated_online:

    st.subheader("Online Answer (LLM)")
    st.write(st.session_state.translated_online)

    if st.button("🔊 Speak Online Answer"):

        lang_code = LANG_MAP[st.session_state.online_lang]

        with st.spinner("Generating audio..."):
            st.session_state.online_audio = generate_audio_bytes(
                st.session_state.translated_online,
                lang_code
            )

    if st.session_state.online_audio:
        st.audio(st.session_state.online_audio, format="audio/mp3")

# -----------------------------------
# FOOTER
# -----------------------------------
st.markdown("---")
st.caption("AI Digital Kisan Call Centre | Multilingual Voice Support 🌾")
