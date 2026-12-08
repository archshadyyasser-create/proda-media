import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.makedirs('out', exist_ok=True)
FP = '/home/claude/fonts/pf/'
W, H = 1080, 1920
GOLD = (226, 194, 126); CREAM = (248, 242, 230)
AR = '/home/claude/fonts/CairoFull-700.ttf'
P = json.load(open('posts.json'))

def inter(sz, w=600):
    f = ImageFont.truetype(FP + 'inter_c677f0.ttf', sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f

def spaced(d, cx, y, text, font, fill, track):
    ws = [d.textlength(c, font=font) for c in text]
    tot = sum(ws) + track * font.size * (len(text) - 1)
    x = cx - tot / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=font, fill=fill); x += w + track * font.size

def ar_center(d, cy, text, size, fill):
    f = ImageFont.truetype(AR, size)
    bb = d.textbbox((0, 0), text, font=f, direction='rtl', language='ar')
    w = bb[2] - bb[0]
    d.text(((W - w) / 2 - bb[0], cy), text, font=f, fill=fill, direction='rtl', language='ar')

LABEL = {('vid', 'ar'): 'ريل جديد', ('img', 'ar'): 'منشور جديد', ('car', 'ar'): 'منشور جديد',
         ('vid', 'en'): 'NEW REEL', ('img', 'en'): 'NEW POST', ('car', 'en'): 'NEW POST'}
CTA = {'vid': {'ar': 'شوف الريل كامل على حسابنا', 'en': 'WATCH IT ON OUR PAGE'},
       'img': {'ar': 'شوف المنشور كامل على حسابنا', 'en': 'SEE IT ON OUR PAGE'},
       'car': {'ar': 'اسحب الصور كاملة على حسابنا', 'en': 'SWIPE THROUGH IT ON OUR PAGE'}}

def card_geom(kind):
    if kind == 'vid':
        cw = 700; ch = round(cw * 16 / 9)   # 1244
        y = 372
    else:
        cw = 860; ch = round(cw * 5 / 4)    # 1075
        y = 430
    return (W - cw) // 2, y, cw, ch

def overlay_png(kind, lang, path, base_rgb=None):
    """text, shadow; if base_rgb given, returns full composed still"""
    x, y, cw, ch = card_geom(kind)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # shadow
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((x, y + 24, x + cw, y + ch + 24), 36, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    ov = Image.alpha_composite(ov, sh)
    d = ImageDraw.Draw(ov)
    # thin gold keyline around card
    d.rounded_rectangle((x - 10, y - 10, x + cw + 10, y + ch + 10), 44, outline=GOLD + (170,), width=2)
    lab = LABEL[(kind, lang)]
    if lang == 'ar':
        ar_center(d, y - 112, lab, 50, GOLD + (255,))
        ar_center(d, y + ch + 44, CTA[kind]['ar'], 40, CREAM + (255,))
    else:
        spaced(d, W / 2, y - 92, lab, inter(34, 650), GOLD + (255,), 0.34)
        spaced(d, W / 2, y + ch + 58, CTA[kind]['en'], inter(28, 550), CREAM + (255,), 0.2)
    ov.save(path)
    return ov

def mask_png(kind, path):
    x, y, cw, ch = card_geom(kind)
    m = Image.new('L', (cw, ch), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 32, fill=255)
    m.save(path)

for sid, t, kind, lang, url, ai in P:
    if kind in ('img', 'car'):
        src = Image.open(f'src/{sid}.jpg').convert('RGB')
        bg = src.resize((round(H * src.width / src.height), H), Image.LANCZOS)
        bx = (bg.width - W) // 2; bg = bg.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(48))
        bg = Image.blend(bg, Image.new('RGB', (W, H), (6, 10, 8)), 0.55).convert('RGBA')
        ov = overlay_png(kind, lang, f'out/{sid}_ov.png')
        x, y, cw, ch = card_geom(kind)
        card = src.resize((cw, ch), Image.LANCZOS)
        m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 32, fill=255)
        comp = Image.alpha_composite(bg, ov)
        comp.paste(card, (x, y), m)
        comp.convert('RGB').save(f'out/{sid}.jpg', quality=93)
    else:
        overlay_png(kind, lang, f'out/{sid}_ov.png')
        mask_png(kind, f'out/{sid}_mask.png')
        x, y, cw, ch = card_geom(kind)
        fc = (f'[0:v]split[a][b];'
              f'[a]scale={W}:{H},gblur=sigma=48,eq=brightness=-0.22:saturation=0.85[bg];'
              f'[b]scale={cw}:{ch}:flags=lanczos,format=rgba[c];[2:v]format=gray[m];[c][m]alphamerge[cr];'
              f'[bg][1:v]overlay=0:0[t1];[t1][cr]overlay={x}:{y},format=yuv420p[v]')
        tmp = f'out/{sid}.tmp.mp4'
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'src/{sid}.mp4', '-i', f'out/{sid}_ov.png', '-loop', '1', '-i', f'out/{sid}_mask.png',
                        '-filter_complex', fc, '-map', '[v]', '-map', '0:a?', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                        '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, f'out/{sid}.mp4')
    print('done', sid)
