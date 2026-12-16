import streamlit as st

st.set_page_config(page_title="Digitalt selvforsvar", page_icon="🛡️")

image_page = st.Page("pages/image_check.py", title="Hvad afslører dit billede?", icon="📷")
password_page = st.Page("pages/password_check.py", title="Er dit password lækket?", icon="🔑")

navigation = st.navigation([image_page, password_page])
navigation.run()
