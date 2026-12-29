"""Render the product photography set used by the storefront.

Run `python tools/generate_product_images.py` after changing bottle shapes,
label text or brand colours. Output: assets/products/*.png (transparent).
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "products"
FONT_BOLD = ROOT / "assets" / "fonts" / "Tajawal-Bold.ttf"
FONT_REG = ROOT / "assets" / "fonts" / "Tajawal-Regular.ttf"

W, H = 800, 950
S = 3
CX = W // 2
BOTTOM = H - 44
RNG = np.random.default_rng(7)

WATER = (36, 138, 176)
RIM = (10, 72, 92)
CAP = (12, 56, 68)


def smoothstep(edge0, edge1, x):
    t = np.clip((x - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def font(path, size):
    return ImageFont.truetype(str(path), max(8, int(round(size))))


def text(draw, xy, value, fnt, fill, rtl=False, anchor="mm"):
    kwargs = {"font": fnt, "fill": fill, "anchor": anchor}
    if rtl:
        kwargs["direction"] = "rtl"
        kwargs["language"] = "ar"
    draw.text(xy, value, **kwargs)


def add_noise(arr, amount=2.4):
    noise = RNG.normal(0, amount, arr.shape[:2])[..., None]
    return np.clip(arr + noise, 0, 255)


def cylinder_shading(t, tint, alpha_base=0.55, rim_strength=0.5):
    """Shade a vertical cylinder: t is -1..1 across the body."""
    nz = np.sqrt(np.clip(1 - t * t, 0, 1))
    shade = 0.60 + 0.55 * nz ** 0.75
    rgb = np.array(tint, dtype=np.float32) * shade[..., None]

    spec = (
        0.95 * np.exp(-(((t + 0.52) / 0.14) ** 2))
        + 0.42 * np.exp(-(((t - 0.64) / 0.085) ** 2))
        + 0.16 * np.exp(-(((t + 0.05) / 0.55) ** 2))
    )
    rgb = rgb * (1 - spec[..., None]) + 255.0 * spec[..., None]

    rim = smoothstep(0.80, 1.0, np.abs(t)) * rim_strength
    rgb = rgb * (1 - rim[..., None]) + np.array(RIM, dtype=np.float32) * rim[..., None]

    alpha = alpha_base + (0.45 - alpha_base) * rim
    return np.clip(rgb, 0, 255), np.clip(alpha, 0, 1)


def soft_shadow(canvas, cx, cy, rx, ry, alpha=70, blur=26):
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        [cx - rx, cy - ry, cx + rx, cy + ry], fill=(9, 58, 74, alpha)
    )
    canvas.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))


def bottle_profile(kind):
    """Half-width profile as (fraction of height, fraction of max width)."""
    if kind == "jug":
        return [
            (0.000, 0.458), (0.006, 0.488), (0.016, 0.500), (0.045, 0.505),
            (0.100, 0.505), (0.700, 0.505), (0.800, 0.500), (0.860, 0.485),
            (0.905, 0.450), (0.940, 0.380), (0.962, 0.290), (0.978, 0.220),
            (0.990, 0.198), (1.000, 0.195),
        ]
    return [
        (0.000, 0.452), (0.008, 0.482), (0.020, 0.497), (0.050, 0.505),
        (0.700, 0.505), (0.780, 0.502), (0.830, 0.492), (0.870, 0.462),
        (0.900, 0.410), (0.925, 0.340), (0.945, 0.270), (0.962, 0.215),
        (0.980, 0.185), (1.000, 0.180),
    ]


def draw_handle(canvas, cx, top_y, width, height):
    """Moulded handle behind the neck of the 19 L jug."""
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    box = [cx - width // 2, top_y - height, cx + width // 2, top_y + height // 4]
    d.arc(box, 180, 360, fill=(214, 242, 248, 235), width=34 * S)
    d.arc(box, 180, 360, fill=(120, 190, 208, 210), width=8 * S)
    inner = [box[0] + 26 * S, box[1] + 24 * S, box[2] - 26 * S, box[3] - 8 * S]
    d.arc(inner, 180, 360, fill=(255, 255, 255, 120), width=6 * S)
    canvas.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.2 * S)))


def draw_cap(canvas, cx, neck_top, cap_w, cap_h, color):
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, x1 = cx - cap_w // 2, cx + cap_w // 2
    y1 = neck_top
    y0 = y1 - cap_h
    d.rounded_rectangle([x0, y0, x1, y1], radius=int(cap_w * 0.14), fill=color + (255,))

    arr = np.asarray(layer, dtype=np.float32).copy()
    xs = np.arange(arr.shape[1])
    t = np.clip((xs - cx) / max(1, cap_w / 2), -1, 1)
    nz = np.sqrt(np.clip(1 - t * t, 0, 1))
    shade = (0.45 + 0.75 * nz)[None, :, None]
    arr[..., :3] = np.clip(arr[..., :3] * shade + 26 * (1 - shade), 0, 255)
    layer = Image.fromarray(arr.astype(np.uint8), "RGBA")

    d = ImageDraw.Draw(layer)
    # cap ridges
    for i in range(1, 16):
        x = x0 + int((x1 - x0) * i / 16)
        d.line([x, y0 + 3 * S, x, y1 - 3 * S], fill=(255, 255, 255, 34), width=S)
    # top rim light and tamper ring
    d.ellipse([x0 + 2 * S, y0 - 5 * S, x1 - 2 * S, y0 + 7 * S], fill=(58, 116, 128, 255))
    d.ellipse([x0 + 8 * S, y0 - 2 * S, x1 - 8 * S, y0 + 4 * S], fill=(96, 158, 170, 255))
    d.rounded_rectangle([x0 - 2 * S, y1 - 4 * S, x1 + 2 * S, y1 + 3 * S], radius=3 * S, fill=(186, 226, 236, 255))
    canvas.alpha_composite(layer)


def draw_label(canvas, cx, top_y, height, half_w, lines, body_mask):
    """Wrap-around label with cylindrical shading and Arabic copy."""
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ly0, ly1 = top_y, top_y + height
    lx0, lx1 = cx - half_w, cx + half_w
    d.rounded_rectangle([lx0, ly0, lx1, ly1], radius=10 * S, fill=(255, 255, 255, 255))

    # fine top/bottom printed rules
    d.rectangle([lx0, ly0 + 2 * S, lx1, ly0 + 4 * S], fill=(228, 240, 244, 255))
    d.rectangle([lx0, ly1 - 4 * S, lx1, ly1 - 2 * S], fill=(228, 240, 244, 255))

    lh = ly1 - ly0
    text(d, (cx, ly0 + lh * 0.13), "PURE DRINKING WATER", font(FONT_REG, lh * 0.055), (108, 152, 160, 255))
    text(d, (cx, ly0 + lh * 0.36), "مياه الواحة", font(FONT_BOLD, lh * 0.165), (8, 62, 74, 255), rtl=True)
    d.rounded_rectangle(
        [cx - half_w * 0.30, ly0 + lh * 0.475, cx + half_w * 0.30, ly0 + lh * 0.487],
        radius=2 * S, fill=(14, 124, 134, 255),
    )
    yy = ly0 + lh * 0.63
    for i, line in enumerate(lines):
        if i == 0:
            text(d, (cx, yy), line, font(FONT_BOLD, lh * 0.115), (12, 90, 102, 255), rtl=True)
            yy += lh * 0.16
        else:
            text(d, (cx, yy), line, font(FONT_REG, lh * 0.055), (96, 132, 140, 255), rtl=True)

    arr = np.asarray(layer, dtype=np.float32).copy()
    xs = np.arange(arr.shape[1])
    t = np.clip((xs - cx) / max(1, half_w), -1, 1)
    nz = np.sqrt(np.clip(1 - t * t, 0, 1))
    shade = (0.80 + 0.24 * nz)[None, :, None]
    arr[..., :3] = np.clip(arr[..., :3] * shade, 0, 255)
    layer = Image.fromarray(arr.astype(np.uint8), "RGBA")

    # sheen across the label
    sheen = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sheen).polygon(
        [(lx0 + half_w * 0.2, ly0), (lx0 + half_w * 0.55, ly0),
         (lx0 + half_w * 0.25, ly1), (lx0 - half_w * 0.1, ly1)],
        fill=(255, 255, 255, 42),
    )
    layer.alpha_composite(sheen.filter(ImageFilter.GaussianBlur(6 * S)))
    canvas.paste(layer, (0, 0), ImageChops.multiply(body_mask, layer.getchannel("A")))


def draw_bottle(name, height, width, cap_h, lines, kind="pet", handle=False, tint=WATER, ribs=False, neck=0.30):
    canvas = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    cx = CX * S
    bottom = BOTTOM * S
    top = bottom - height * S
    max_hw = width * S / 2

    prof = np.array(bottle_profile(kind))
    ys = np.arange(top, bottom)
    frac = 1 - (ys - top) / max(1, bottom - top - 1)
    hw = np.interp(frac, prof[:, 0], prof[:, 1])
    kernel = np.hanning(31)
    kernel /= kernel.sum()
    hw = np.convolve(np.pad(hw, 15, mode="edge"), kernel, mode="same")[15:-15]
    hw = hw / prof[:, 1].max() * max_hw

    xs = np.arange(cx - int(max_hw * 1.05), cx + int(max_hw * 1.05))
    dx = (xs - cx)[None, :]
    inside = np.abs(dx) <= hw[:, None]
    t = np.clip(dx / hw[:, None], -1, 1)

    soft_shadow(canvas, cx, bottom + 10 * S, int(max_hw * 0.95), 22 * S, alpha=40, blur=22 * S)
    soft_shadow(canvas, cx, bottom + 2 * S, int(max_hw * 0.70), 10 * S, alpha=52, blur=12 * S)


    rgb, alpha = cylinder_shading(t, tint, alpha_base=0.50, rim_strength=0.60)

    # water body is denser at the bottom, plastic clearer near the shoulder
    depth = ((1 - frac)[:, None] ** 1.3)
    rgb = rgb * (1 - 0.16 * depth[..., None]) + np.array((18, 96, 124)) * (0.16 * depth[..., None])

    if ribs:
        band = 0.5 + 0.5 * np.cos(frac[:, None] * np.pi * 22)
        rgb = rgb * (1 - 0.07 * band[..., None]) + 255 * (0.05 * band[..., None])

    base_band = smoothstep(0.035, 0.0, (1 - frac))[:, None] * 0.55
    rgb = rgb * (1 - base_band[..., None]) + np.array((16, 88, 112)) * base_band[..., None]

    # mould seam and edge glow
    seam = np.exp(-(((t - 0.0) / 0.012) ** 2)) * 0.10
    rgb = rgb * (1 - seam[..., None]) + 255 * seam[..., None]

    arr = np.zeros((len(ys), len(xs), 4), dtype=np.float32)
    arr[..., :3] = rgb
    arr[..., 3] = alpha * inside * 255
    body = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    canvas.alpha_composite(body, (int(xs[0]), int(ys[0])))

    body_mask_full = Image.new("L", canvas.size, 0)
    body_mask_full.paste(Image.fromarray((inside * 255).astype(np.uint8), "L"), (int(xs[0]), int(ys[0])))

    # label
    label_h = int(height * S * 0.245)
    label_top = int(top + height * S * 0.575 - label_h / 2)
    draw_label(canvas, cx, label_top, label_h, int(max_hw * 0.88), lines, body_mask_full)

    # condensation
    cond = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(cond)
    for _ in range(150):
        y = RNG.integers(int(top + height * S * 0.30), int(bottom - 6 * S))
        row = int((y - top) / max(1, bottom - top - 1) * (len(hw) - 1))
        r = int(RNG.integers(1, 3) * S)
        x = int(cx + RNG.uniform(-0.85, 0.85) * hw[row])
        cd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(RNG.integers(45, 95))))
    cond = cond.filter(ImageFilter.GaussianBlur(0.7 * S))
    body_mask = Image.fromarray((inside * 255).astype(np.uint8), "L")
    mask_layer = Image.new("L", canvas.size, 0)
    mask_layer.paste(body_mask, (int(xs[0]), int(ys[0])))
    canvas.alpha_composite(Image.composite(cond, Image.new("RGBA", canvas.size, (0, 0, 0, 0)), mask_layer))

    # neck + cap
    neck_top = int(top)
    cap_w = int(width * neck * 1.06 * S)
    draw_cap(canvas, cx, neck_top, cap_w, cap_h * S, CAP)

    canvas = canvas.resize((W, H), Image.LANCZOS)
    arr = np.asarray(canvas, dtype=np.float32).copy()
    arr[..., :3] = add_noise(arr[..., :3], 2.2)
    canvas = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

    canvas.save(OUT / name, "PNG")
    print("wrote", name)


def draw_carton(name, height, width, lines):
    canvas = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    cx = CX * S
    bottom = BOTTOM * S
    bw = int(width * S)
    bh = int(height * S)
    x0, x1 = cx - bw // 2, cx + bw // 2
    y0, y1 = bottom - bh, bottom
    depth = int(bw * 0.14)

    soft_shadow(canvas, cx, bottom + 2 * S, int(bw * 0.48), 14 * S, alpha=40, blur=16 * S)

    d = ImageDraw.Draw(canvas)
    # right side
    rise = int(depth * 0.62)
    d.polygon([(x1, y0), (x1 + depth, y0 - rise), (x1 + depth, y1 - rise), (x1, y1)],
              fill=(150, 104, 58, 255))
    # top face
    d.polygon([(x0, y0), (x0 + depth, y0 - rise), (x1 + depth, y0 - rise), (x1, y0)],
              fill=(212, 168, 116, 255))

    # front face with cardboard shading
    front = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    arr = np.zeros((bh, bw, 4), dtype=np.float32)
    xx = np.linspace(-1, 1, bw)[None, :]
    yy = np.linspace(0, 1, bh)[:, None]
    base = np.array((198, 152, 102), dtype=np.float32)
    shade = (0.92 - 0.14 * np.abs(xx)) * (1.02 - 0.12 * yy)
    arr[..., :3] = base * shade[..., None]
    arr[..., 3] = 255
    front = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    canvas.alpha_composite(front, (x0, y0))

    d = ImageDraw.Draw(canvas)
    d.rectangle([x0, y0, x1, y1], outline=(126, 88, 48, 255), width=2 * S)

    # printed label panel
    lab = [x0 + int(bw * 0.07), y0 + int(bh * 0.16), x1 - int(bw * 0.07), y0 + int(bh * 0.84)]
    d.rounded_rectangle(lab, radius=10 * S, fill=(252, 254, 255, 255), outline=(176, 214, 222, 255), width=2 * S)
    lx = (lab[0] + lab[2]) // 2
    lh = lab[3] - lab[1]
    text(d, (lx, lab[1] + lh * 0.13), "PURE DRINKING WATER", font(FONT_REG, 9 * S), (108, 152, 160, 255))
    text(d, (lx, lab[1] + lh * 0.33), "مياه الواحة", font(FONT_BOLD, 26 * S), (8, 62, 74, 255), rtl=True)
    d.rounded_rectangle([lx - int(bw * 0.16), lab[1] + int(lh * 0.46), lx + int(bw * 0.16), lab[1] + int(lh * 0.472)],
                        radius=2 * S, fill=(14, 124, 134, 255))
    yy = lab[1] + lh * 0.60
    for i, line in enumerate(lines):
        if i == 0:
            text(d, (lx, yy), line, font(FONT_BOLD, 19 * S), (12, 90, 102, 255), rtl=True)
            yy += lh * 0.16
        else:
            text(d, (lx, yy), line, font(FONT_REG, 10 * S), (96, 132, 140, 255), rtl=True)

    # hand holes
    for bx in (x0 + int(bw * 0.25), x0 + int(bw * 0.75)):
        by = y0 - int(rise * 0.45)
        d.ellipse([bx - 18 * S, by - 9 * S, bx + 18 * S, by + 9 * S], fill=(74, 48, 26, 255))
        d.ellipse([bx - 14 * S, by - 6 * S, bx + 14 * S, by + 4 * S], fill=(206, 162, 110, 255))

    # shrink-wrap sheen
    sheen = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sheen).polygon(
        [(x0 + int(bw * 0.06), y0 + int(bh * 0.04)), (x0 + int(bw * 0.30), y0 + int(bh * 0.04)),
         (x0 + int(bw * 0.10), y1 - int(bh * 0.06)), (x0 + int(bw * 0.02), y1 - int(bh * 0.06))],
        fill=(255, 255, 255, 46),
    )
    canvas.alpha_composite(sheen.filter(ImageFilter.GaussianBlur(5 * S)))

    canvas = canvas.resize((W, H), Image.LANCZOS)
    arr = np.asarray(canvas, dtype=np.float32).copy()
    arr[..., :3] = add_noise(arr[..., :3], 2.0)
    canvas = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    canvas.save(OUT / name, "PNG")
    print("wrote", name)


OUT.mkdir(parents=True, exist_ok=True)
draw_bottle("bottle-19l-returnable.png", 800, 370, 52, ["19 لتر", "5 جالون · قابلة للاستبدال"], kind="jug", handle=True, ribs=True, neck=0.205)
draw_bottle("bottle-19l-nonreturnable.png", 800, 340, 50, ["19 لتر", "5 جالون · غير قابلة للاستبدال"], kind="jug", handle=False, ribs=True, neck=0.205)
draw_carton("carton-5l-4pack.png", 640, 350, ["4 × 5 لتر", "كرتون 4 عبوات"])
draw_bottle("bottle-2l.png", 700, 200, 56, ["2 لتر", "قارورة عائلية"])
draw_bottle("bottle-1.5l.png", 660, 186, 52, ["1.5 لتر", "قارورة عائلية"])
draw_bottle("bottle-500ml.png", 540, 150, 44, ["500 مل", "حجم يومي"])
draw_bottle("bottle-330ml.png", 490, 138, 40, ["330 مل", "حجم مكتبي"])
draw_bottle("bottle-200ml.png", 440, 120, 36, ["200 مل", "حجم صغير"])
