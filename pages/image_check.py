"""Page: "Hvad afslører dit billede?"

Shows the hidden information (EXIF metadata) in an uploaded photo, such as the phone model,
when the photo was taken and where, and offers a cleaned copy without any of it.

Streamlit reruns this whole file from top to bottom every time the user does something,
so the page is written in the order it is shown.
"""

import io
from datetime import datetime

import streamlit as st
from PIL import ExifTags, Image, ImageOps, UnidentifiedImageError


def to_decimal(dms: tuple) -> float:
    """Convert GPS degrees, minutes and seconds to decimal degrees.

    Example: (55, 40, 34.2) becomes 55.676. One degree is 60 minutes,
    and one minute is 60 seconds, just like hours on a clock.
    """
    degrees, minutes, seconds = dms
    return float(degrees) + float(minutes) / 60 + float(seconds) / 3600


st.title("📷 Hvad afslører dit billede?")
st.write("Upload et billede, så viser vi, hvilke skjulte oplysninger der gemmer sig i filen.")

# The file is only kept in memory (never saved to disk) and is deleted by Streamlit
# when the user removes it, uploads another file or closes the tab.
uploaded_file = st.file_uploader("Vælg et billede", type=["jpg", "jpeg", "png", "webp"])
st.caption(
    "🔒 Billedet gemmes ikke. Det slettes, når du fjerner det med krydset eller lukker fanen."
)

if uploaded_file is None:
    st.info("Upload et billede for at komme i gang.")
    st.stop()  # Nothing to show yet, so skip the rest of the page.

# --- Open the image -------------------------------------------------------------------
# `type=[...]` above only checks the file name, so we still have to check that the file
# really is an image. load() reads the whole file now, so a broken file fails here.
try:
    image = Image.open(uploaded_file)
    image.load()
except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
    # UnidentifiedImageError: not an image. OSError: broken or incomplete file.
    # DecompressionBombError: so huge it could crash the server (a known attack).
    st.error("Filen kunne ikke åbnes som et billede. Er den måske ødelagt?")
    st.stop()

st.image(uploaded_file, caption=uploaded_file.name)

# --- Read the metadata ----------------------------------------------------------------
# EXIF is split into sections (IFDs). The main section has the phone model,
# the Exif section has the date, and the GPSInfo section has the location.
exif = image.getexif()
gps = exif.get_ifd(ExifTags.IFD.GPSInfo)
exif_details = exif.get_ifd(ExifTags.IFD.Exif)

# .get() returns None instead of crashing when a field is missing.
phone = exif.get(ExifTags.Base.Model)
taken_at = exif_details.get(ExifTags.Base.DateTimeOriginal)

st.subheader("Det står der i filen")
st.write("Telefon:", phone if phone else "ukendt")

# EXIF stores dates as text like "2026:12:01 21:14:00". We read it as a real date and
# show it the Danish way. A missing date gives TypeError, a broken one ValueError.
try:
    moment = datetime.strptime(taken_at, "%Y:%m:%d %H:%M:%S")
    st.write("Taget:", moment.strftime("%d-%m-%Y kl. %H:%M"))
except (TypeError, ValueError):
    st.write("Taget: ukendt")

# The GPS data can be missing (KeyError) or broken (TypeError, ValueError, ZeroDivisionError).
try:
    latitude = to_decimal(gps[ExifTags.GPS.GPSLatitude])
    longitude = to_decimal(gps[ExifTags.GPS.GPSLongitude])

    # South of the equator and west of Greenwich are negative numbers.
    if gps.get(ExifTags.GPS.GPSLatitudeRef) == "S":
        latitude = -latitude
    if gps.get(ExifTags.GPS.GPSLongitudeRef) == "W":
        longitude = -longitude

    st.write("Billedet er taget her:")
    st.map({"lat": [latitude], "lon": [longitude]})
except (KeyError, TypeError, ValueError, ZeroDivisionError):
    st.write("Billedet indeholder ingen GPS-oplysninger.")

# --- Make a cleaned copy --------------------------------------------------------------
st.subheader("Hent en kopi uden skjulte oplysninger")

# Instead of deleting the metadata field by field (and maybe missing one), we build a
# brand-new image from the pixels only. Then no metadata can come along.
# First we rotate the pixels according to EXIF, because the "rotate this image" note
# disappears with the metadata, and the photo would otherwise end up sideways.
upright = ImageOps.exif_transpose(image)
rgb = upright.convert("RGB")  # A plain colour image, so it can always be saved as JPEG.
clean = Image.frombytes("RGB", rgb.size, rgb.tobytes())

# Save to a "file in memory" instead of the disk, so the user's photo is never stored.
output = io.BytesIO()
clean.save(output, format="JPEG", quality=95)

st.download_button(
    "Hent renset billede",
    data=output.getvalue(),
    file_name="renset_billede.jpg",
    mime="image/jpeg",
)