import streamlit as st
from gtts import gTTS
from io import BytesIO

def generate_audio_bytes(text, lang_code):
    """Generate audio bytes using gTTS for browser playback"""
    try:
        if not text or text.strip() == "":
            st.warning("No text to convert to audio")
            return None

        st.info(f"Creating gTTS object for language: {lang_code}")
        tts = gTTS(text=text, lang=lang_code, slow=False)

        audio_buffer = BytesIO()
        st.info("Writing audio to buffer...")
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        audio_bytes = audio_buffer.read()
        st.info(f"Audio generated successfully: {len(audio_bytes)} bytes")
        return audio_bytes

    except Exception as e:
        st.error(f"gTTS Error: {str(e)}")
        return None

st.title("Audio Test")

text_input = st.text_input("Enter text to convert to audio:", "Hello world")
lang_input = st.selectbox("Select language:", ["en", "te", "hi"])

if st.button("Generate Audio"):
    audio_bytes = generate_audio_bytes(text_input, lang_input)
    if audio_bytes:
        st.session_state.test_audio = audio_bytes
        st.success("Audio generated!")

if "test_audio" in st.session_state:
    st.audio(st.session_state.test_audio, format="audio/mp3")