import streamlit as st

st.title("🔑 Er dit password lækket?")
st.write(
    "Tjek, om dit password er blevet offentliggjort i et datalæk. "
    "Står det på listen, kan kriminelle bruge det til at komme ind på dine konti, "
    "så du bør skifte det med det samme."
)

with st.form("password_form", clear_on_submit=True):
    password = st.text_input("Dit password", type="password")
    submitted = st.form_submit_button("Tjek password")

if not submitted:
    st.stop()

if not password:
    st.warning("Skriv et password først.")
    st.stop()

st.write(f"Dit password er {len(password)} tegn langt.")
