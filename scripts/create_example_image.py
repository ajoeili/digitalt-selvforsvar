"""Create the example image in examples/sofa_for_sale.jpg.

The image is a drawn sofa with fake but realistic metadata, just like a phone would add:
a phone model, a date, a serial number and a GPS position. The position is
Rådhuspladsen in Copenhagen, a public place, so no real person's address is used.

Use the image to test the app and as a demo. Run the script with:

    uv run python scripts/create_example_image.py
"""

from pathlib import Path

from PIL import ExifTags, Image, ImageDraw

# The project folder is two levels up from this file, so the script works from any folder.
OUTPUT = Path(__file__).resolve().parent.parent / "examples" / "sofa_for_sale.jpg"


def draw_sofa() -> Image.Image:
    """Draw a simple sofa with rectangles. Only the picture, no metadata."""
    image = Image.new("RGB", (800, 600), "#e9e4da")  # Wall
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 450, 800, 600), fill="#b08d6a")  # Floor
    draw.rounded_rectangle((150, 200, 650, 330), radius=30, fill="#3d6b8c")  # Backrest
    draw.rounded_rectangle((150, 310, 650, 420), radius=20, fill="#4a7fa5")  # Seat
    draw.rounded_rectangle((110, 260, 200, 430), radius=25, fill="#3d6b8c")  # Left armrest
    draw.rounded_rectangle((600, 260, 690, 430), radius=25, fill="#3d6b8c")  # Right armrest
    for x in (180, 600):  # Legs
        draw.rectangle((x, 430, x + 20, 470), fill="#5a4632")
    draw.text((300, 80), "TIL SALG - 500 KR.", fill="#333333", font_size=28)
    return image


def build_exif() -> Image.Exif:
    """Build the hidden metadata. EXIF is split into sections (IFDs), like on a real phone."""
    exif = Image.Exif()
    # Main section: phone and software.
    exif[ExifTags.Base.Make] = "Apple"
    exif[ExifTags.Base.Model] = "iPhone 15"
    exif[ExifTags.Base.Software] = "18.6.2"

    # Exif section: when the photo was taken and the camera's serial number.
    exif_ifd = exif.get_ifd(ExifTags.IFD.Exif)
    exif_ifd[ExifTags.Base.DateTimeOriginal] = "2026:12:01 21:14:00"
    exif_ifd[ExifTags.Base.BodySerialNumber] = "F2LZK3XQN7"

    # GPS section: degrees, minutes, seconds. N = north, E = east.
    gps_ifd = exif.get_ifd(ExifTags.IFD.GPSInfo)
    gps_ifd[ExifTags.GPS.GPSLatitudeRef] = "N"
    gps_ifd[ExifTags.GPS.GPSLatitude] = (55.0, 40.0, 34.2)
    gps_ifd[ExifTags.GPS.GPSLongitudeRef] = "E"
    gps_ifd[ExifTags.GPS.GPSLongitude] = (12.0, 34.0, 6.0)
    return exif


# Only runs when the file is started directly, not if another file imports it.
if __name__ == "__main__":
    OUTPUT.parent.mkdir(exist_ok=True)
    draw_sofa().save(OUTPUT, format="JPEG", quality=90, exif=build_exif().tobytes())
    print(f"Saved: {OUTPUT}")
