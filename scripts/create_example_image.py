"""
Creates an example image with fake but realistic metadata

Run is with: uv run python scripts/create_example_image.py
"""

from pathlib import Path

from PIL import ExifTags, Image, ImageDraw

OUTPUT = Path(__file__).resolve().parent.parent / "examples" / "sofa_for_sale.jpg"


def draw_sofa() -> Image.Image:
    image = Image.new("RGB", (800, 600), "#e9e4da")  # Wall
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 450, 800, 600), fill="#b08d6a")  # Floor
    draw.rounded_rectangle((150, 200, 650, 330), radius=30, fill="#3d6b8c")  # Backrest
    draw.rounded_rectangle((150, 310, 650, 420), radius=20, fill="#4a7fa5")  # Seat
    draw.rounded_rectangle((110, 260, 200, 430), radius=25, fill="#3d6b8c")  # Left armrest
    draw.rounded_rectangle((600, 260, 690, 430), radius=25, fill="#3d6b8c")  # Right armrest
    for x in (180, 600):  # Ben
        draw.rectangle((x, 430, x + 20, 470), fill="#5a4632")
    draw.text((300, 80), "TIL SALG - 500 KR.", fill="#333333", font_size=28)
    return image


def build_exif() -> Image.Exif:
    exif = Image.Exif()
    exif[ExifTags.Base.Make] = "Apple"
    exif[ExifTags.Base.Model] = "iPhone 15"
    exif[ExifTags.Base.Software] = "18.6.2"

    exif_ifd = exif.get_ifd(ExifTags.IFD.Exif)
    exif_ifd[ExifTags.Base.DateTimeOriginal] = "2026:12:01 21:14:00"
    exif_ifd[ExifTags.Base.BodySerialNumber] = "F2LZK3XQN7"

    gps_ifd = exif.get_ifd(ExifTags.IFD.GPSInfo)
    gps_ifd[ExifTags.GPS.GPSLatitudeRef] = "N"
    gps_ifd[ExifTags.GPS.GPSLatitude] = (55.0, 40.0, 34.2)
    gps_ifd[ExifTags.GPS.GPSLongitudeRef] = "E"
    gps_ifd[ExifTags.GPS.GPSLongitude] = (12.0, 34.0, 6.0)
    return exif


if __name__ == "__main__":
    OUTPUT.parent.mkdir(exist_ok=True)
    draw_sofa().save(OUTPUT, format="JPEG", quality=90, exif=build_exif().tobytes())
    print(f"Gemt: {OUTPUT}")
