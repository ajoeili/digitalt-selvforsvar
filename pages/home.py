"""Page: front page.

Explains in plain Danish what the app is for, when to use each tool, and how to find
around. Written after a user test where a 70-year-old needed help with exactly that.
"""

import streamlit as st

st.title("🛡️ Digitalt selvforsvar")
st.write(
    "Små, gratis værktøjer, der hjælper dig med at passe på dig selv på nettet. "
    "Du behøver ikke at vide noget om computere for at bruge dem."
)

# --- Tool 1: images -------------------------------------------------------------------
st.subheader("📷 Hvad afslører dit billede?")
st.write(
    "Når du tager et billede med din telefon, gemmer den ofte skjulte oplysninger i "
    "billedfilen: **hvor** billedet er taget, **hvornår**, og **hvilken telefon** du har. "
    "Oplysningerne kan ikke ses på selve billedet, men alle, der får filen, kan finde dem."
)
st.write(
    "**Brug det, før du sender et billede til en, du ikke kender.** For eksempel når du "
    "sælger en sofa på DBA, lægger billeder op på FaceBook eller sender billeder på mail."
)
st.markdown(
    """
**Sådan gør du:**
1. Vælg billedet.
2. Se, hvilke oplysninger, der gemmer sig i filen.
3. Tryk på **Hent renset billede**, og send den rensede kopi, uden gemte oplysninger, 
i stedet for originalen.
"""
)
# A big, clear button is easier to find than the menu, especially for new users.
# st.switch_page sends the user to another page of the app.
if st.button("📷 Tjek et billede", type="primary"):
    st.switch_page("pages/image_check.py")

# --- Tool 2: passwords ----------------------------------------------------------------
st.subheader("🔑 Er dit password lækket?")
st.write(
    "Når en virksomhed bliver ramt af et datalæk, havner brugernes passwords nogle gange "
    "på nettet. Kriminelle prøver så de samme passwords andre steder, fx på din mail."
)
st.write(
    "**Brug det, hvis du har haft det samme password i lang tid eller bruger det flere steder.** "
    "Er det fundet i et datalæk, bør du skifte det alle de steder, du bruger det."
)
if st.button("🔑 Tjek et password", type="primary"):
    st.switch_page("pages/password_check.py")

# --- How to find around and privacy ---------------------------------------------------
st.subheader("🧭 Sådan finder du rundt")
st.write(
    "Brug knapperne ovenfor, eller vælg et værktøj i menuen i venstre side. "
    "På en mobiltelefon er menuen skjult: Tryk på pilene » øverst til venstre for at åbne den."
)

st.subheader("🔒 Er det sikkert at bruge?")
st.write(
    "Dine billeder og passwords bliver aldrig gemt. De bliver kun brugt, mens du har siden "
    "åben, og slettes, når du lukker den. Koden bag appen er offentlig, så alle kan se "
    "præcis, hvad den gør."
)
