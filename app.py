
import streamlit as st
import requests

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
            url = "https://api.mymemory.translated.net/get"

            params = {
                "q": user_text,
                "langpair": (
                    f"{languages[source_name]}|"
                    f"{languages[target_name]}"
                )
            }

            response = requests.get(
                url,
                params=params,
                timeout=20
            )

            response.raise_for_status()
            data = response.json()

            if data.get("responseStatus") == 200:
                result = data["responseData"]["translatedText"]

                st.subheader("Translated Text")
                st.success(result)
            else:
                st.error("Translation service is unavailable.")

        except requests.exceptions.RequestException:
            st.error("Network error. Please try again later.")

        except Exception:
            st.error("Something went wrong. Please try again.")

st.caption("CodeAlpha AI Internship Project")
