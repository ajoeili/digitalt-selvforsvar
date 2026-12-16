import io
from datetime import datetime

import streamlit as st
from PIL import ExifTags, Image, ImageOps, UnidentifiedImageError


def to_decimal(dms):
    degrees, minutes, seconds = dms
    return float(degrees) + float(minutes) / 60 + float(seconds) / 3600


st.title("📷 Hvad afslører dit billede?")
st.write("Upload et billede, så viser vi, hvilke skjulte oplysninger der gemmer sig i filen.")

uploaded_file = st.file_uploader("Vælg et billede", type=["jpg", "jpeg", "png", "webp"])
st.caption(
    "🔒 Billedet gemmes ikke. Det slettes, når du fjerner det med krydset eller lukker fanen."
)

if uploaded_file is None:
    st.info("Upload et billede for at komme i gang.")
    st.stop()

# Try to open the image. If it fails, show a friendly message and stop.
try:
    image = Image.open(uploaded_file)
    image.load()
except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
    st.error("Filen kunne ikke åbnes som et billede. Er den måske ødelagt?")
    st.stop()

st.image(uploaded_file, caption=uploaded_file.name)

exif = image.getexif()
gps = exif.get_ifd(ExifTags.IFD.GPSInfo)
exif_details = exif.get_ifd(ExifTags.IFD.Exif)

phone = exif.get(ExifTags.Base.Model)
taken_at = exif_details.get(ExifTags.Base.DateTimeOriginal)

st.subheader("Det står der i filen")
st.write("Telefon:", phone if phone else "ukendt")

# The date can be missing or invalid.
try:
    moment = datetime.strptime(taken_at, "%Y:%m:%d %H:%M:%S")
    st.write("Taget:", moment.strftime("%d-%m-%Y kl. %H:%M"))
except (TypeError, ValueError):
    st.write("Taget: ukendt")

# The GPS data can be missing or incomplete.
try:
    latitude = to_decimal(gps[ExifTags.GPS.GPSLatitude])
    longitude = to_decimal(gps[ExifTags.GPS.GPSLongitude])

    # South of the equator and west of Greenwich are negative.
    if gps.get(ExifTags.GPS.GPSLatitudeRef) == "S":
        latitude = -latitude
    if gps.get(ExifTags.GPS.GPSLongitudeRef) == "W":
        longitude = -longitude

    st.write("Billedet er taget her:")
    st.map({"lat": [latitude], "lon": [longitude]})
except (KeyError, TypeError, ValueError, ZeroDivisionError):
    st.write("Billedet indeholder ingen GPS-oplysninger.")

st.subheader("Hent en kopi uden skjulte oplysninger")

# Build a brand-new image from the pixels only, so no metadata can come along.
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
