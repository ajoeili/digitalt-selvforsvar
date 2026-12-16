import streamlit as st

st.set_page_config(page_title="Digitalt selvforsvar", page_icon="🛡️")

st.title("🛡️ Digitalt selvforsvar")
st.write("Upload et billede, så viser vi, hvilke skjulte oplysninger der gemmer sig i filen.")

uploaded_file = st.file_uploader("Vælg et billede", type=["jpg", "jpeg", "png", "webp"])

if uploaded_file is None:
    st.info("Upload et billede for at komme i gang.")
    st.stop()

st.image(uploaded_file, caption=uploaded_file.name)
st.write(f"Filen fylder {uploaded_file.size / 1024:.0f} KB.")

