import streamlit as st
from PIL import ExifTags, Image

def to_decimal(dms):
    degrees, minutes, seconds = dms
    return float(degrees) + float(minutes) / 60 + float(seconds) / 3600

st.set_page_config(page_title="Digitalt selvforsvar", page_icon="🛡️")

st.title("🛡️ Digitalt selvforsvar")
st.write("Upload et billede, så viser vi, hvilke skjulte oplysninger der gemmer sig i filen.")

uploaded_file = st.file_uploader("Vælg et billede", type=["jpg", "jpeg", "png", "webp"])

if uploaded_file is None:
    st.info("Upload et billede for at komme i gang.")
    st.stop()

st.image(uploaded_file, caption=uploaded_file.name)

image = Image.open(uploaded_file)
exif = image.getexif()
gps = exif.get_ifd(ExifTags.IFD.GPSInfo)

st.subheader("Det står der i filen")
st.write("Telefon:", exif.get(ExifTags.Base.Model))
if gps:
    latitude = to_decimal(gps[ExifTags.GPS.GPSLatitude])
    longitude = to_decimal(gps[ExifTags.GPS.GPSLongitude])
    st.write("Billedet er taget her:")
    st.map({"lat": [latitude], "lon": [longitude]})
else:
    st.write("Billedet indeholder ingen GPS-oplysninger.")