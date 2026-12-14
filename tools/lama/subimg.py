"""Render each subtitle cue to a transparent 1080x330 PNG with Raqm shaping (correct Arabic
joining, لا ligature and right-to-left order), white text with a soft dark shadow."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
AR = ImageFont.truetype(F + 'IBMPlexSansArabic-Medium.ttf', 68)
EN = ImageFont.truetype(F + 'Inter-Medium.otf', 40)
W, HH = 1080, 330

def render(ar, en, out):
    base = Image.new('RGBA', (W, HH), (0, 0, 0, 0))
    txt = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    sh = Image.new('L', (W, HH), 0); ds = ImageDraw.Draw(sh)
    boxes = []
    size = 68
    while True:
        AR = ImageFont.truetype(F + 'IBMPlexSansArabic-Medium.ttf', size)
        bb = d.textbbox((0, 0), ar, font=AR, direction='rtl', language='ar')
        if bb[2] - bb[0] <= W - 120 or size <= 52: break
        size -= 2
    x = (W - (bb[2] - bb[0])) // 2 - bb[0]; y = 20
    for dd, fill in ((ds, 200), (d, (255, 255, 255, 255))):
        dd.text((x, y), ar, font=AR, fill=fill, direction='rtl', language='ar', stroke_width=2 if dd is ds else 0, stroke_fill=200 if dd is ds else None)
    boxes.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
    ey = y + 112
    for li, line in enumerate(en.split('\n')):
        bb2 = d.textbbox((0, 0), line, font=EN)
        ex = (W - (bb2[2] - bb2[0])) // 2 - bb2[0]; yy = ey + li * 52
        ds.text((ex, yy), line, font=EN, fill=200, stroke_width=2, stroke_fill=200)
        d.text((ex, yy), line, font=EN, fill=(237, 237, 237, 255))
        boxes.append((ex + bb2[0], yy + bb2[1], ex + bb2[2], yy + bb2[3]))
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    shadow = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: int(v * 0.75)))
    base = Image.alpha_composite(base, shadow); base = Image.alpha_composite(base, txt)
    base.save(out)
    # collision / bounds check
    for i in range(len(boxes)):
        a = boxes[i]
        assert a[0] >= 40 and a[2] <= W - 40 and a[3] <= HH, ('out of bounds', ar, en)
        for j in range(i + 1, len(boxes)):
            b = boxes[j]
            assert not (a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]), ('overlap', ar, en)
