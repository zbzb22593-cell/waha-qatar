"""Compose the social sharing card (assets/og-share.jpg) from brand assets."""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og-share.jpg"
FONT_BOLD = ROOT / "assets" / "fonts" / "Tajawal-Bold.ttf"
FONT_REG = ROOT / "assets" / "fonts" / "Tajawal-Regular.ttf"

W, H = 1200, 630
TEAL = (14, 124, 134)
DARK = (10, 64, 74)


def font(path, size):
    return ImageFont.truetype(str(path), size)


def rtl_text(draw, xy, value, fnt, fill, anchor="rm"):
    draw.text(xy, value, font=fnt, fill=fill, anchor=anchor, direction="rtl", language="ar")


def gradient(size, top, bottom):
    w, h = size
    ramp = np.linspace(0, 1, h)[:, None, None]
    arr = np.array(top, dtype=np.float32) * (1 - ramp) + np.array(bottom, dtype=np.float32) * ramp
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


canvas = gradient((W, H), (246, 252, 254), (219, 241, 247))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse([-240, -300, 640, 440], fill=(255, 255, 255, 150))
canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70)))

halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(halo).ellipse([40, 120, 560, 640], fill=(255, 255, 255, 120))
canvas.alpha_composite(halo.filter(ImageFilter.GaussianBlur(60)))

d = ImageDraw.Draw(canvas)
wave = [(0, 600)] + [(x, 596 - int(26 * np.sin(x / W * 3.1))) for x in range(0, W + 20, 20)] + [(W, H), (0, H)]
d.polygon(wave, fill=TEAL)

logo = Image.open(ROOT / "assets" / "logo.png").convert("RGBA")
logo.thumbnail((430, 130), Image.LANCZOS)
canvas.alpha_composite(logo, (W - logo.width - 64, 44))

rtl_text(d, (W - 64, 250), "نضارة الطبيعة في كل قطرة", font(FONT_BOLD, 56), DARK)
rtl_text(d, (W - 64, 320), "مياه شرب معبأة — توصيل داخل الدوحة", font(FONT_REG, 30), (16, 104, 116))

badge_font = font(FONT_BOLD, 24)
for label, y in (("الدفع عند الاستلام", 372), ("إرجاع خلال 7 أيام", 442)):
    w = int(d.textlength(label, font=badge_font, direction="rtl", language="ar")) + 64
    d.rounded_rectangle([W - 64 - w, y, W - 64, y + 58], radius=29,
                        fill=(255, 255, 255, 240), outline=(178, 219, 227, 255), width=2)
    rtl_text(d, (W - 64 - w // 2, y + 30), label, badge_font, (12, 90, 102), anchor="mm")

jug = Image.open(ROOT / "assets" / "products" / "bottle-19l-returnable.png").convert("RGBA")
jug.thumbnail((330, 430), Image.LANCZOS)
small = Image.open(ROOT / "assets" / "products" / "bottle-1.5l.png").convert("RGBA")
small.thumbnail((140, 340), Image.LANCZOS)

shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).ellipse([60, 520, 470, 572], fill=(9, 58, 74, 55))
canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(26)))
canvas.alpha_composite(jug, (70, 596 - jug.height))
canvas.alpha_composite(small, (400, 596 - small.height))

canvas.convert("RGB").save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
print("wrote", OUT)
