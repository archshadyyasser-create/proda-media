"""Reel cover + Instagram story for a Lama reel.

usage: python3 covers.py frame.jpg "عنوان عربي" "English line" cover.jpg story.jpg

Cover: full-bleed frame, dark top band baked in, Arabic title (gold, max 2 lines) + English line,
small PRODA logo at the bottom. Story: the cover as a rounded card over a blurred copy, with
"ريل جديد" above and "شوف الريل كامل على حسابنا" below. Every text box is checked for overlap and
bounds (the script stops with an error instead of saving a collided layout). Output is flat JPEG.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, 'fonts')
W, H = 1080, 1920
ONE_LINE = '--one-line' in sys.argv   # shrink a short title to one line (keeps faces/objects clear)
GOLD = (214, 182, 118); WHITE = (244, 241, 236)

def font_ar(s): return ImageFont.truetype(os.path.join(F, 'IBMPlexSansArabic-Medium.ttf'), s)
def font_en(s): return ImageFont.truetype(os.path.join(F, 'Inter-Medium.otf'), s)

def check(boxes, w, h, margin=40):
    for i, a in enumerate(boxes):
        assert a[0] >= margin and a[2] <= w - margin and a[1] >= 0 and a[3] <= h, ('out of bounds', a)
        for b in boxes[i + 1:]:
            assert not (a[0] < b[2] + 0 and b[0] < a[2] and a[1] < b[3] + 12 and b[1] < a[3] + 12), ('collision', a, b)

def wrap_ar(d, text, fnt, maxw):
    if '\n' in text:   # explicit break from the caller (keeps short words like في off the line end)
        return [l.strip() for l in text.split('\n') if l.strip()]
    words = text.split(); lines = []; cur = ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        bb = d.textbbox((0, 0), t, font=fnt, direction='rtl', language='ar')
        if bb[2] - bb[0] > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur); return lines

def cover(frame, ar, en, out):
    im = Image.open(frame).convert('RGB')
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + .5), int(im.height * s + .5)), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    # bake a dark band at the top and a light one at the bottom (no alpha in output)
    band = Image.new('L', (1, H))
    for y in range(H):
        v = 0
        if y < 820: v = int(190 if y < 420 else 190 * (1 - (y - 420) / 400) ** 1.2)
        if y > 1300: v = max(v, min(190, int(185 * ((y - 1300) / 330) ** 1.2)))   # dark enough for the logo at y<1650
        band.putpixel((0, y), v)
    band = band.resize((W, H))
    im = Image.composite(Image.new('RGB', (W, H), (8, 8, 8)), im, band)
    d = ImageDraw.Draw(im); boxes = []
    size = 104
    while True:
        fa = font_ar(size); lines = wrap_ar(d, ar, fa, W - 160)
        if len(lines) <= (1 if ONE_LINE else 2) or size <= 76: break
        size -= 4
    assert len(lines) <= 2, 'title too long for 2 lines'
    y = 275   # Instagram's grid shows y 240-1680 only: all text and the logo stay inside 270-1650 (16 Dec 2026)
    for ln in lines:
        bb = d.textbbox((0, 0), ln, font=fa, direction='rtl', language='ar')
        x = (W - (bb[2] - bb[0])) // 2 - bb[0]
        d.text((x + 3, y + 4), ln, font=fa, fill=(0, 0, 0), direction='rtl', language='ar')
        d.text((x, y), ln, font=fa, fill=GOLD, direction='rtl', language='ar')
        boxes.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3])); y += int(size * 1.45)
    fe = font_en(42); bb = d.textbbox((0, 0), en, font=fe)
    while bb[2] - bb[0] > W - 160:
        fe = font_en(fe.size - 2); bb = d.textbbox((0, 0), en, font=fe)
    x = (W - (bb[2] - bb[0])) // 2 - bb[0]; y += 18
    d.text((x, y), en, font=fe, fill=WHITE); boxes.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
    lg = Image.open(os.path.join(HERE, 'logo.png')).convert('RGBA'); lw = 300
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    lx, ly = (W - lw) // 2, 1645 - lg.height
    im.paste(lg, (lx, ly), lg); boxes.append((lx, ly, lx + lw, ly + lg.height))
    check(boxes, W, H)
    assert all(b[1] >= 270 and b[3] <= 1650 for b in boxes), ('outside the Instagram grid crop', boxes)
    im.save(out, quality=93); return im

def story(cov, out):
    bg = cov.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BICUBIC)
    bg = Image.blend(bg, Image.new('RGB', (W, H), (10, 10, 10)), 0.45)
    cw = 760; ch = int(cw * H / W)
    card = cov.resize((cw, ch), Image.LANCZOS)
    m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 46, fill=255)
    cx, cy = (W - cw) // 2, 300
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 8, cy + 18, cx + cw + 8, cy + ch + 18), 46, fill=160)
    bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, sh.filter(ImageFilter.GaussianBlur(22)))
    bg.paste(card, (cx, cy), m)
    d = ImageDraw.Draw(bg); boxes = [(cx, cy, cx + cw, cy + ch)]
    for txt, y, sz, col in (('ريل جديد', 150, 76, GOLD), ('شوف الريل كامل على حسابنا', cy + ch + 70, 54, WHITE)):
        fa = font_ar(sz); bb = d.textbbox((0, 0), txt, font=fa, direction='rtl', language='ar')
        x = (W - (bb[2] - bb[0])) // 2 - bb[0]
        d.text((x, y), txt, font=fa, fill=col, direction='rtl', language='ar')
        boxes.append((x + bb[0], y + bb[1], x + bb[2], y + bb[3]))
    check(boxes, W, H)
    bg.save(out, quality=92)

if __name__ == '__main__':
    frame, ar, en, cout, sout = sys.argv[1:6]
    c = cover(frame, ar, en, cout); story(c, sout); print('ok', cout, sout)
