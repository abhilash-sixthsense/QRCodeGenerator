import os
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFont
from dotenv import load_dotenv


load_dotenv()


def get_font(size, bold=True):
    """
    Cross-platform font loader.

    Priority:
    1. Bundled Inter font
    2. Arial
    3. Noto Sans
    4. Liberation Sans
    5. DejaVu Sans
    """

    if bold:
        fonts = [
            "fonts/Inter-SemiBold.ttf",

            # Windows
            "C:/Windows/Fonts/arialbd.ttf",

            # macOS
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",

            # Linux
            "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
    else:
        fonts = [
            "fonts/Inter-Regular.ttf",

            # Windows
            "C:/Windows/Fonts/arial.ttf",

            # macOS
            "/System/Library/Fonts/Supplemental/Arial.ttf",

            # Linux
            "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]

    for font in fonts:
        if Path(font).exists():
            return ImageFont.truetype(font, size)

    print("Warning: No external font found. Using default font.")
    return ImageFont.load_default()


def add_logo(qr_img, logo_path, bg_color):
    """
    Adds logo in QR center.
    """

    if not logo_path or not Path(logo_path).exists():
        return qr_img

    logo = Image.open(logo_path).convert("RGBA")

    qr_width, qr_height = qr_img.size

    logo_size = qr_width // 5

    logo.thumbnail(
        (logo_size, logo_size),
        Image.Resampling.LANCZOS
    )

    logo_bg = Image.new(
        "RGBA",
        (logo.size[0] + 20, logo.size[1] + 20),
        bg_color
    )

    logo_bg.paste(
        logo,
        (
            (logo_bg.width - logo.width) // 2,
            (logo_bg.height - logo.height) // 2
        ),
        logo
    )

    position = (
        (qr_width - logo_bg.width) // 2,
        (qr_height - logo_bg.height) // 2
    )

    qr_img.paste(
        logo_bg,
        position,
        logo_bg
    )

    return qr_img


def add_bottom_text(
    qr_img,
    text,
    font_size,
    color,
    bg_color
):
    """
    Adds text below QR.
    """

    if not text:
        return qr_img

    font = get_font(font_size, bold=True)

    temp = Image.new("RGB", (1, 1))
    draw = ImageDraw.Draw(temp)

    bbox = draw.textbbox(
        (0, 0),
        text,
        font=font
    )

    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    padding = font_size // 2

    new_height = (
        qr_img.height
        + text_height
        + padding
    )

    output = Image.new(
        "RGB",
        (qr_img.width, new_height),
        bg_color
    )

    output.paste(qr_img, (0, 0))

    draw = ImageDraw.Draw(output)

    x = (qr_img.width - text_width) // 2
    y = qr_img.height + (padding // 2)

    draw.text(
        (x, y),
        text,
        fill=color,
        font=font
    )

    return output


def create_qr():

    url = os.getenv(
        "QR_URL",
        "https://hireapt.in"
    )

    fill_color = os.getenv(
        "FILL_COLOR",
        "#06528B"
    )

    back_color = os.getenv(
        "BACK_COLOR",
        "#FFFFFF"
    )

    box_size = int(
        os.getenv(
            "BOX_SIZE",
            "15"
        )
    )

    version = int(
        os.getenv(
            "VERSION",
            "5"
        )
    )

    logo_path = os.getenv(
        "LOGO_PATH",
        "logo.png"
    )

    bottom_text = os.getenv(
        "BOTTOM_TEXT",
        "hireapt.in"
    )

    font_size = int(
        os.getenv(
            "FONT_SIZE",
            "70"
        )
    )


    qr = qrcode.QRCode(
        version=version,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)


    qr_img = qr.make_image(
        fill_color=fill_color,
        back_color=back_color
    ).convert("RGB")


    qr_img = add_logo(
        qr_img,
        logo_path,
        back_color
    )


    qr_img = add_bottom_text(
        qr_img,
        bottom_text,
        font_size,
        fill_color,
        back_color
    )


    output = "generated_qr.png"

    qr_img.save(
        output,
        dpi=(300, 300)
    )

    print(
        f"Created: {output}"
    )


if __name__ == "__main__":
    create_qr()