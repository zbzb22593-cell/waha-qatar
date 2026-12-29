from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'products'
FONT_BOLD = ROOT / 'assets' / 'fonts' / 'Tajawal-Bold.ttf'
FONT_REG = ROOT / 'assets' / 'fonts' / 'Tajawal-Regular.ttf'
S = 2
W, H = 800, 950
CX = W // 2
BOTTOM = H - 50


def font(path, size):
    return ImageFont.truetype(str(path), max(6, int(size * S)))


def vgrad(w, h, top, bottom):
    img = Image.new('RGBA', (w, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3))
        for x in range(w):
            px[x, y] = (*c, 255)
    return img


def shadow(canvas, cx, cy, w, h, alpha=48, blur=18):
    layer = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], fill=(8, 48, 58, alpha))
    canvas.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur * S)))


def rounded_mask(size, radius):
    mask = Image.new('L', size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return mask


def paste_gradient(canvas, box, top, bottom, radius):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    canvas.paste(vgrad(w, h, top, bottom), (x0, y0), rounded_mask((w, h), radius))


def text(draw, xy, value, f, fill, rtl=False, anchor='mm'):
    kwargs = {'font': f, 'fill': fill, 'anchor': anchor}
    if rtl:
        kwargs['direction'] = 'rtl'
        kwargs['language'] = 'ar'
    draw.text(xy, value, **kwargs)


def label(canvas, cx, cy, w, h, lines):
    sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(
        [cx - w // 2, cy - h // 2 + 4 * S, cx + w // 2, cy + h // 2 + 6 * S],
        radius=14 * S, fill=(8, 55, 65, 38))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6 * S)))
    x0, y0, x1, y1 = cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2
    fw, fh = w / S, h / S
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([x0, y0, x1, y1], radius=14 * S, fill=(255, 255, 255, 255), outline=(205, 232, 237, 255), width=max(1, S))
    # soft top sheen
    sheen = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sheen).rounded_rectangle([x0 + 2 * S, y0 + 2 * S, x1 - 2 * S, y0 + int(h * 0.30)], radius=11 * S, fill=(255, 255, 255, 120))
    canvas.alpha_composite(sheen)
    d = ImageDraw.Draw(canvas)
    text(d, (cx, y0 + h * 0.14), 'PURE DRINKING WATER', font(FONT_REG, max(6.5, fh * 0.052)), (120, 158, 164, 255))
    text(d, (cx, y0 + h * 0.39), 'مياه شرب', font(FONT_BOLD, max(13, fh * 0.175)), (10, 64, 74, 255), rtl=True)
    d.rounded_rectangle([cx - w * 0.17, y0 + h * 0.535, cx + w * 0.17, y0 + h * 0.548], radius=2 * S, fill=(14, 124, 134, 255))
    yy = y0 + h * 0.675
    for i, line in enumerate(lines):
        if i == 0:
            text(d, (cx, yy), line, font(FONT_BOLD, max(11, fh * 0.155)), (13, 92, 102, 255), rtl=True)
            yy += h * 0.16
        else:
            text(d, (cx, yy), line, font(FONT_REG, max(7, fh * 0.068)), (100, 135, 141, 255), rtl=True)


def bottle(name, height, body_w, neck_w, cap_h, lines, handle=False, cap_color=(9, 50, 60), body_bottom=(70, 183, 209), ribs=True):
    canvas = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    cx = CX * S
    bottom = int((H + height) * 0.5 * S)
    bh = int(height * 0.68 * S)
    neck_h = int(height * 0.085 * S)
    cap_h = int(cap_h * S)
    body_w = int(body_w * S)
    neck_w = int(neck_w * S)
    body_top_y = bottom - bh
    shadow(canvas, cx, bottom + 6 * S, int(body_w * 1.22), 40 * S, alpha=45, blur=18)
    if handle:
        hd = ImageDraw.Draw(canvas)
        hx0, hx1 = cx - int(body_w * 0.43), cx + int(body_w * 0.43)
        hy0 = body_top_y - int(height * 0.31 * S)
        hy1 = body_top_y + int(height * 0.02 * S)
        hd.arc([hx0, hy0, hx1, hy1], start=180, end=360, fill=(176, 229, 239, 255), width=26 * S)
        hd.arc([hx0 + 12 * S, hy0 + 12 * S, hx1 - 12 * S, hy1 - 10 * S], start=180, end=360, fill=(248, 254, 255, 210), width=6 * S)
    body_box = [cx - body_w // 2, body_top_y, cx + body_w // 2, bottom]
    paste_gradient(canvas, body_box, (205, 242, 248), body_bottom, int(body_w * 0.17))
    tint = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(tint).rounded_rectangle(body_box, radius=int(body_w * 0.17), fill=(40, 165, 195, 60))
    canvas.alpha_composite(tint)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle(body_box, radius=int(body_w * 0.17), outline=(59, 158, 178, 255), width=max(1, 2 * S))
    # subtle inner water shading and highlights
    inner = [body_box[0] + 5 * S, body_box[1] + 5 * S, body_box[2] - 5 * S, body_box[3] - 5 * S]
    overlay = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle(inner, radius=int(body_w * 0.15), outline=(255, 255, 255, 80), width=S)
    hl = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.rounded_rectangle([body_box[0] + int(body_w * 0.09), body_box[1] + int(bh * 0.09), body_box[0] + int(body_w * 0.18), body_box[3] - int(bh * 0.07)], radius=7 * S, fill=(255, 255, 255, 135))
    hd.rounded_rectangle([body_box[2] - int(body_w * 0.15), body_box[1] + int(bh * 0.15), body_box[2] - int(body_w * 0.11), body_box[3] - int(bh * 0.12)], radius=4 * S, fill=(255, 255, 255, 60))
    canvas.alpha_composite(hl.filter(ImageFilter.GaussianBlur(2 * S)))
    if ribs:
        for i in range(1, 6):
            y = body_box[1] + int(bh * (0.17 + i * 0.11))
            od.line([body_box[0] + int(body_w * 0.14), y, body_box[2] - int(body_w * 0.14), y], fill=(255, 255, 255, 45), width=max(1, S))
    # shoulder and neck
    shoulder_y = body_top_y - neck_h
    d.polygon([(cx - neck_w // 2, shoulder_y), (cx - body_w // 2 + int(body_w * 0.06), body_top_y + int(bh * 0.035)), (cx + body_w // 2 - int(body_w * 0.06), body_top_y + int(bh * 0.035)), (cx + neck_w // 2, shoulder_y)], fill=(192, 238, 246, 255))
    d.line([(cx - neck_w // 2, shoulder_y), (cx - body_w // 2 + int(body_w * 0.06), body_top_y + int(bh * 0.035))], fill=(59, 158, 178, 255), width=2 * S)
    d.line([(cx + neck_w // 2, shoulder_y), (cx + body_w // 2 - int(body_w * 0.06), body_top_y + int(bh * 0.035))], fill=(59, 158, 178, 255), width=2 * S)
    neck_box = [cx - neck_w // 2, shoulder_y - int(neck_h * 0.32), cx + neck_w // 2, body_top_y]
    paste_gradient(canvas, neck_box, (230, 250, 253), (130, 211, 226), int(neck_w * 0.18))
    d.rounded_rectangle(neck_box, radius=int(neck_w * 0.18), outline=(59, 158, 178, 255), width=2 * S)
    # cap
    cap_w = int(neck_w * 0.92)
    cap_y1 = shoulder_y - int(neck_h * 0.32)
    cap_y0 = cap_y1 - cap_h
    cap_box = [cx - cap_w // 2, cap_y0, cx + cap_w // 2, cap_y1]
    d.rounded_rectangle(cap_box, radius=int(cap_w * 0.12), fill=cap_color + (255,))
    for i in range(1, 11):
        x = cap_box[0] + int((cap_box[2] - cap_box[0]) * i / 11)
        od.line([x, cap_box[1] + 3 * S, x, cap_box[3] - 3 * S], fill=(255, 255, 255, 40), width=max(1, S))
    od.rounded_rectangle([cap_box[0] + 2 * S, cap_box[1] + 2 * S, cap_box[2] - 2 * S, cap_box[1] + int(cap_h * 0.26)], radius=int(cap_w * 0.10), fill=(255, 255, 255, 55))
    d.rounded_rectangle([cap_box[0] - 2 * S, cap_box[3] - 3 * S, cap_box[2] + 2 * S, cap_box[3] + 2 * S], radius=3 * S, fill=(176, 229, 239, 255))
    canvas.alpha_composite(overlay)
    # label
    label(canvas, cx, body_top_y + int(bh * 0.56), int(body_w * 0.80), int(bh * 0.35), lines)
    # glossy reflection
    refl = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(refl).rounded_rectangle([body_box[0] + int(body_w * 0.035), body_box[1] + int(bh * 0.05), body_box[0] + int(body_w * 0.10), body_box[3] - int(bh * 0.09)], radius=5 * S, fill=(255, 255, 255, 65))
    canvas.alpha_composite(refl.filter(ImageFilter.GaussianBlur(3 * S)))
    canvas = canvas.resize((W, H), Image.LANCZOS)
    canvas.save(OUT / name, 'PNG')
    print('wrote', name)


def carton(name, height, width, lines):
    canvas = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    cx = CX * S
    bottom = int((H + height) * 0.5 * S)
    bw = int(width * S)
    bh = int(height * S)
    x0, x1 = cx - bw // 2, cx + bw // 2
    y0, y1 = bottom - bh, bottom
    shadow(canvas, cx, bottom + 5 * S, int(bw * 1.18), 42 * S, alpha=45, blur=18)
    d = ImageDraw.Draw(canvas)
    depth = int(bw * 0.12)
    d.polygon([(x1, y0 + depth), (x1 + depth, y0 + int(depth * 0.45)), (x1 + depth, y1 - depth), (x1, y1)], fill=(170, 122, 73, 255))
    d.polygon([(x0, y0), (x0 + depth, y0 - int(depth * 0.55)), (x1 + depth, y0 - int(depth * 0.55)), (x1, y0)], fill=(212, 164, 109, 255))
    paste_gradient(canvas, [x0, y0, x1, y1], (210, 164, 110), (170, 120, 70), 4 * S)
    d.rectangle([x0, y0, x1, y1], outline=(124, 84, 44, 255), width=2 * S)
    lab = [x0 + int(bw * 0.09), y0 + int(bh * 0.18), x1 - int(bw * 0.09), y0 + int(bh * 0.80)]
    d.rounded_rectangle(lab, radius=12 * S, fill=(250, 254, 255, 255), outline=(160, 210, 218, 255), width=2 * S)
    lx = (lab[0] + lab[2]) // 2
    lh = lab[3] - lab[1]
    text(d, (lx, lab[1] + lh * 0.16), 'PURE DRINKING WATER', font(FONT_REG, 10), (105, 145, 150, 255))
    text(d, (lx, lab[1] + lh * 0.38), 'مياه شرب', font(FONT_BOLD, 26), (10, 64, 74, 255), rtl=True)
    d.rounded_rectangle([lx - int(bw * 0.18), lab[1] + int(lh * 0.52), lx + int(bw * 0.18), lab[1] + int(lh * 0.535)], radius=2 * S, fill=(14, 124, 134, 255))
    yy = lab[1] + lh * 0.66
    for i, line in enumerate(lines):
        if i == 0:
            text(d, (lx, yy), line, font(FONT_BOLD, 23), (13, 92, 102, 255), rtl=True)
            yy += lh * 0.16
        else:
            text(d, (lx, yy), line, font(FONT_REG, 11), (100, 135, 141, 255), rtl=True)
    for i in range(4):
        bx = x0 + int(bw * (0.22 + i * 0.19))
        by = y0 - int(depth * 0.12)
        d.ellipse([bx - 17 * S, by - 8 * S, bx + 17 * S, by + 8 * S], fill=(9, 50, 60, 255))
        d.ellipse([bx - 13 * S, by - 6 * S, bx + 13 * S, by + 4 * S], fill=(38, 105, 116, 255))
    sheen = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sheen).polygon([(x0 + int(bw * 0.05), y0 + int(bh * 0.05)), (x0 + int(bw * 0.32), y0 + int(bh * 0.05)), (x0 + int(bw * 0.10), y1 - int(bh * 0.08)), (x0 + int(bw * 0.02), y1 - int(bh * 0.08))], fill=(255, 255, 255, 36))
    canvas.alpha_composite(sheen.filter(ImageFilter.GaussianBlur(4 * S)))
    canvas = canvas.resize((W, H), Image.LANCZOS)
    canvas.save(OUT / name, 'PNG')
    print('wrote', name)


OUT.mkdir(parents=True, exist_ok=True)
bottle('bottle-19l-returnable.png', 820, 360, 118, 78, ['19 لتر', '5 جالون · قابلة للاستبدال'], handle=True, body_bottom=(28, 140, 172), ribs=True)
bottle('bottle-19l-nonreturnable.png', 820, 340, 110, 70, ['19 لتر', 'غير قابلة للاستبدال'], handle=False, cap_color=(16, 70, 86), body_bottom=(42, 156, 188), ribs=True)
carton('carton-5l-4pack.png', 660, 430, ['4 × 5 لتر', 'كرتون 4 عبوات'])
bottle('bottle-2l.png', 700, 235, 78, 52, ['2 لتر', 'قارورة عائلية'], body_bottom=(42, 156, 188))
bottle('bottle-1.5l.png', 660, 205, 70, 48, ['1.5 لتر', 'قارورة عائلية'], body_bottom=(42, 156, 188))
bottle('bottle-500ml.png', 540, 158, 58, 40, ['500 مل', 'حجم يومي'], body_bottom=(50, 164, 194))
bottle('bottle-330ml.png', 490, 140, 52, 36, ['330 مل', 'حجم مكتبي'], body_bottom=(54, 167, 197))
bottle('bottle-200ml.png', 430, 122, 46, 32, ['200 مل', 'حجم صغير'], body_bottom=(58, 170, 200))
