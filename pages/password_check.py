import hashlib

import httpx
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

st.caption(
    "🔒 Dit password bliver aldrig gemt, og det sendes aldrig videre. "
    "Vi sender kun et lille, anonymt brudstykke til tjenesten Have I Been Pwned, "
    "så de ikke kan se, hvilket password du har tjekket."
)

if not submitted:
    st.stop()

if not password:
    st.warning("Skriv et password først.")
    st.stop()

# Turn the password into a SHA-1 hash, e.g. "7A8F3...".
password_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
prefix = password_hash[:5]
suffix = password_hash[5:]

# Ask the service. Many things can go wrong on the internet, so we catch the errors.
try:
    response = httpx.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=5)
    response.raise_for_status()
except httpx.TimeoutException:
    st.error("Tjenesten svarede ikke i tide. Prøv igen om lidt.")
    st.stop()
except httpx.HTTPStatusError as error:
    st.error(f"Tjenesten svarede med en fejl ({error.response.status_code}). Prøv igen senere.")
    st.stop()
except httpx.RequestError:
    st.error("Kunne ikke få forbindelse til tjenesten. Er du på internettet?")
    st.stop()

# Each line in the response looks like "SUFFIX:COUNT".
count = 0
for line in response.text.splitlines():
    line_suffix, _, line_count = line.partition(":")
    if line_suffix == suffix:
        count = int(line_count)
        break

if count > 0:
    count_text = f"{count:,}".replace(",", ".")
    st.error(
        f"**Dit password er fundet {count_text} gange i datalæk.** "
        "Skift det med det samme alle de steder, du bruger det."
    )
else:
    st.success(
        "**Dit password blev ikke fundet i kendte datalæk.** "
        "Det betyder ikke, at det er stærkt, kun at det ikke står på listen."
    )
