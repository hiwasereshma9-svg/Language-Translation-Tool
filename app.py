
import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text into different languages.")

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Arabic": "ar",
    "Chinese (Simplified)": "zh-CN",
    "Bengali": "bn",
    "Marathi": "mr"
}

col1, col2 = st.columns(2)

with col1:
    source_name = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:
    target_name = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

user_text = st.text_area(
    "Enter Text",
    placeholder="Type something here...",
    height=120
)

if st.button("Translate", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text.")

    elif source_name == target_name:
        st.warning("Choose different languages.")

    else:
        try:
            translator = GoogleTranslator(
                source=languages[source_name],
                target=languages[target_name]
            )

            result = translator.translate(user_text)

            if result:
                st.subheader("Translated Text")
                st.success(result)
            else:
                st.error("No translation received.")

        except Exception as error:
            st.error(f"Translation Error: {error}")
            st.exception(error)

st.caption("CodeAlpha AI Internship Project")
