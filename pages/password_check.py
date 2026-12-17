"""Page: "Er dit password lækket?"

Checks whether a password appears in known data leaks, using the free
Pwned Passwords service from Have I Been Pwned (https://haveibeenpwned.com/Passwords).

The password is never sent to the service. We use a method called k-anonymity:
1. Turn the password into a SHA-1 hash (a one-way code that cannot be turned back).
2. Send only the first 5 characters of the hash to the service.
3. The service returns every leaked hash that starts with those 5 characters
   (usually several hundred), and we check ourselves if ours is among them.
So the service never learns which password was checked.
"""

import hashlib

import httpx
import streamlit as st

st.title("🔑 Er dit password lækket?")
st.write(
    "Tjek, om dit password er blevet offentliggjort i et datalæk. "
    "Står det på listen, kan kriminelle bruge det til at komme ind på dine konti, "
    "så du bør skifte det med det samme."
)

# A form only reruns the page when the button is pressed, not on every keystroke.
# clear_on_submit=True empties the field afterwards, so the password does not stay on screen.
with st.form("password_form", clear_on_submit=True):
    password = st.text_input("Dit password", type="password")  # Shown as dots.
    submitted = st.form_submit_button("Tjek password")

st.caption(
    "🔒 Dit password bliver aldrig gemt, og det sendes aldrig videre. "
    "Vi sender kun et lille, anonymt brudstykke til tjenesten Have I Been Pwned, "
    "så de ikke kan se, hvilket password du har tjekket."
)

if not submitted:
    st.stop()  # The button has not been pressed yet.

if not password:
    st.warning("Skriv et password først.")
    st.stop()

# --- Hash the password ----------------------------------------------------------------
# SHA-1 is the hash the service uses. It works on bytes, so the text is encoded first.
# The service answers in upper case, so we use upper case too, to be able to compare.
password_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
prefix = password_hash[:5]  # Sent to the service.
suffix = password_hash[5:]  # Never leaves the app. Used to find our hash in the answer.

# --- Ask the service ------------------------------------------------------------------
# Many things can go wrong on the internet, so each kind of error gets its own message.
# The order matters: a timeout is also a RequestError, so the more specific one comes first.
try:
    response = httpx.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=5)
    response.raise_for_status()  # Turns error codes like 503 into an HTTPStatusError.
except httpx.TimeoutException:
    st.error("Tjenesten svarede ikke i tide. Prøv igen om lidt.")
    st.stop()
except httpx.HTTPStatusError as error:
    st.error(f"Tjenesten svarede med en fejl ({error.response.status_code}). Prøv igen senere.")
    st.stop()
except httpx.RequestError:
    st.error("Kunne ikke få forbindelse til tjenesten. Er du på internettet?")
    st.stop()

# --- Look for our hash in the answer --------------------------------------------------
# Each line looks like "SUFFIX:COUNT", e.g. "0018A45C4D1DEF81644B54AB7F969B88D65:21",
# where COUNT is how many times the password has been seen in leaks.
# partition() never crashes, even if a line unexpectedly has no colon.
count = 0
for line in response.text.splitlines():
    line_suffix, _, line_count = line.partition(":")
    if line_suffix == suffix:
        count = int(line_count)
        break  # Found it, no need to look further.

# --- Show the result ------------------------------------------------------------------
if count > 0:
    count_text = f"{count:,}".replace(",", ".")  # 1,234,567 becomes the Danish 1.234.567
    st.error(
        f"**Dit password er fundet {count_text} gange i datalæk.** "
        "Skift det med det samme alle de steder, du bruger det."
    )
else:
    # Not found does not mean strong, only that it is not on the list.
    st.success(
        "**Dit password blev ikke fundet i kendte datalæk.** "
        "Det betyder ikke, at det er stærkt, kun at det ikke står på listen."
    )
