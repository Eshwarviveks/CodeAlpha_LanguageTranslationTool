# save as language_translation_free.py
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import io
import base64

st.title("🌍 Free Language Translation Tool (Deep Translator)")
st.write("Translate text without API keys using deep-translator.")

# Input text
text = st.text_area("Enter Text to Translate:")

# Language options
languages = {
    'English': 'en',
    'Telugu': 'te',
    'Hindi': 'hi',
    'French': 'fr',
    'Spanish': 'es',
    'German': 'de',
    'Chinese (Simplified)': 'zh-cn',
    'Japanese': 'ja'
}

src_lang = st.selectbox("Select Source Language", list(languages.keys()))
dest_lang = st.selectbox("Select Target Language", list(languages.keys()))

if st.button("Translate"):
    if text.strip() != "":
        # Translation
        translated_text = GoogleTranslator(source=languages[src_lang], target=languages[dest_lang]).translate(text)
        st.success(f"**Translated Text ({dest_lang}):** {translated_text}")

        # Copy button
        copy_code = f"""
        <button onclick="navigator.clipboard.writeText('{translated_text}')">
            📋 Copy Translated Text
        </button>
        """
        st.markdown(copy_code, unsafe_allow_html=True)

        # Text-to-Speech in memory
        mp3_fp = io.BytesIO()
        tts = gTTS(translated_text, lang=languages[dest_lang])
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0)

        # Play audio
        st.audio(mp3_fp, format="audio/mp3")

        # Download audio button
        b64 = base64.b64encode(mp3_fp.read()).decode()
        href = f'<a href="data:audio/mp3;base64,{b64}" download="translated.mp3">⬇️ Download Audio</a>'
        st.markdown(href, unsafe_allow_html=True)
    else:
        st.warning("⚠️ Please enter some text.")
