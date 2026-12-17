"""Entry point for Digitalt selvforsvar.

Run the app with:  uv run streamlit run app.py

This file only sets up the page and the menu. Each page lives in its own file in pages/.
"""

import streamlit as st

# Must be the first Streamlit command, and it applies to every page in the app.
st.set_page_config(page_title="Digitalt selvforsvar", page_icon="🛡️")

home_page = st.Page("pages/home.py", title="Forside", icon="🏠")
image_page = st.Page("pages/image_check.py", title="Hvad afslører dit billede?", icon="📷")
password_page = st.Page("pages/password_check.py", title="Er dit password lækket?", icon="🔑")

# The first page in the list is the one users see when they open the app.
navigation = st.navigation([home_page, image_page, password_page])
navigation.run()
