import io
from datetime import datetime

import streamlit as st
from PIL import ExifTags, Image, ImageOps

def to_decimal(dms):
    degrees, minutes, seconds = dms
    return float(degrees) + float(minutes) / 60 + float(seconds) / 3600

st.set_page_config(page_title="Digitalt selvforsvar", page_icon="🛡️")

st.title("🛡️ Digitalt selvforsvar")
st.write("Upload et billede, så viser vi, hvilke skjulte oplysninger der gemmer sig i filen.")

uploaded_file = st.file_uploader("Vælg et billede", type=["jpg", "jpeg", "png", "webp"])
st.caption(
    "🔒 Billedet gemmes ikke. Det slettes, når du fjerner det med krydset "
    "eller lukker fanen."
)

if uploaded_file is None:
    st.info("Upload et billede for at komme i gang.")
    st.stop()

st.image(uploaded_file, caption=uploaded_file.name)

image = Image.open(uploaded_file)
exif = image.getexif()
gps = exif.get_ifd(ExifTags.IFD.GPSInfo)

exif_details = exif.get_ifd(ExifTags.IFD.Exif)

phone = exif.get(ExifTags.Base.Model)
taken_at = exif_details.get(ExifTags.Base.DateTimeOriginal)

st.subheader("Det står der i filen")
st.write("Telefon:", phone if phone else "ukendt")
if taken_at:
    moment = datetime.strptime(taken_at, "%Y:%m:%d %H:%M:%S")
    st.write("Taget:", moment.strftime("%d-%m-%Y kl. %H:%M"))
else:
    st.write("Taget: ukendt")

if gps:
    latitude = to_decimal(gps[ExifTags.GPS.GPSLatitude])
    longitude = to_decimal(gps[ExifTags.GPS.GPSLongitude])
    st.write("Billedet er taget her:")
    st.map({"lat": [latitude], "lon": [longitude]})
else:
    st.write("Billedet indeholder ingen GPS-oplysninger.")


st.subheader("Hent en kopi uden skjulte oplysninger")

upright = ImageOps.exif_transpose(image)
rgb = upright.convert("RGB")
clean = Image.frombytes("RGB", rgb.size, rgb.tobytes())

output = io.BytesIO()
clean.save(output, format="JPEG", quality=95)

st.download_button(
    "Hent renset billede",
    data=output.getvalue(),
    file_name="renset_billede.jpg",
    mime="image/jpeg",
)