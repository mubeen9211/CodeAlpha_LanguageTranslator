import streamlit as st
from deep_translator import GoogleTranslator

# Page configuration
st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)
with st.sidebar:
    st.header("About")
    st.write("""
    This application translates text into multiple languages using Google Translator.
    
    **Technology Used**
    - Python
    - Streamlit
    - Deep Translator
    """)
# Translation history
if "history" not in st.session_state:
    st.session_state.history = []

# Language list
languages = [
    "auto",
    "english",
    "urdu",
    "arabic",
    "french",
    "spanish",
    "german",
    "italian",
    "turkish",
    "hindi",
    "chinese (simplified)",
    "japanese",
    "korean",
    "russian"
]

# Title
st.title("🌍 AI Language Translation Tool")
st.write("Translate text instantly into different languages.")

# Language selection
col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("Source Language", languages)

with col2:
    target = st.selectbox("Target Language", languages[1:])

st.info(f"Translating from **{source.title()}** to **{target.title()}**")

# Input text
text = st.text_area(
    "Enter text",
    height=180,
    placeholder="Type something here..."
)

# Character counter
st.caption(f"Characters: {len(text)}")

# Buttons
col1, col2 = st.columns(2)

with col1:
    translate = st.button("🌐 Translate", use_container_width=True)

with col2:
    clear = st.button("🗑 Clear", use_container_width=True)

if clear:
    st.rerun()

if translate:

    if text.strip():

        with st.spinner("Translating..."):

            try:

                translated = GoogleTranslator(
                    source=source,
                    target=target
                ).translate(text)

                st.success("Translation Successful!")

                st.subheader("✅ Translated Text")

                st.text_area(
                    "",
                    translated,
                    height=180
                )

                st.session_state.history.append({
                    "Input": text,
                    "Output": translated
                })

            except Exception as e:
                st.error(e)

    else:
        st.warning("Please enter some text.")

# Translation History
if st.session_state.history:

    st.divider()

    st.subheader("🕒 Translation History")

    for item in reversed(st.session_state.history):

        st.markdown("**Original:**")
        st.write(item["Input"])

        st.markdown("**Translated:**")
        st.write(item["Output"])

        st.divider()

# Footer
st.markdown(
    "<center><b>Developed by Mubeen Hussain | Practice Project</b></center>",
    unsafe_allow_html=True
)