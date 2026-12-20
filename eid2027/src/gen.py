from PIL import Image
# crops (source px) -> prepared images
def crop(src, box, out, size):
    Image.open(src).convert('RGB').crop(box).resize(size, Image.LANCZOS).save(out, quality=94)
# photo spot with sign: centre on crescent + sign, aspect 1080:960
crop('photospot_eid.png', (400, 120, 1160, 796), 'img_ps.jpg', (1080, 960))
crop('hosp_eid.png', (420, 160, 1180, 836), 'img_hosp.jpg', (1080, 960))
crop('r-003.jpg', (242, 0, 1078, 743), 'img_tent.jpg', (1080, 960))
crop('photospot_eid.png', (520, 190, 1060, 670), 'img_ps2.jpg', (1080, 960))
# thumbs for grid (square-ish 470x380)
crop('r-002.jpg', (500, 80, 1400, 808), 't_cres.jpg', (470, 318))
crop('photospot_eid.png', (420, 140, 1140, 722), 't_ps.jpg', (470, 318))
crop('r-005.jpg', (300, 60, 1140, 739), 't_fac.jpg', (470, 318))
crop('hosp_eid.png', (380, 200, 1220, 878), 't_hosp.jpg', (470, 318))

HEAD = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:A;src:url(alexandria-arabic-400-normal.woff2);font-weight:400}
@font-face{font-family:A;src:url(alexandria-arabic-500-normal.woff2);font-weight:500}
@font-face{font-family:A;src:url(alexandria-arabic-600-normal.woff2);font-weight:600}
@font-face{font-family:A;src:url(alexandria-arabic-700-normal.woff2);font-weight:700}
@font-face{font-family:A;src:url(alexandria-latin-500-normal.woff2);font-weight:500;unicode-range:U+0000-00FF}
@font-face{font-family:A;src:url(alexandria-latin-700-normal.woff2);font-weight:700;unicode-range:U+0000-00FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0b1330;overflow:hidden;font-family:A,sans-serif;color:#fff}
.s{position:relative;width:1080px;height:1350px;background:#0b1330}
.top{position:absolute;left:80px;right:80px;top:70px}
.kicker{font-weight:600;font-size:32px;color:#d9b66e;line-height:1.3}
h1{font-weight:700;font-size:66px;line-height:1.3;margin-top:14px}
h2{font-weight:500;font-size:32px;line-height:1.5;margin-top:14px;color:#ece8df}
.hero{position:absolute;left:0;right:0;bottom:0;height:960px}
.hero img{width:1080px;height:960px;display:block}
.fade{position:absolute;left:0;right:0;top:0;height:120px;background:linear-gradient(#0b1330,rgba(11,19,48,0))}
.note{position:absolute;bottom:28px;left:40px;font-size:22px;color:#fff;font-weight:500;text-shadow:0 1px 6px #000}
.logo{position:absolute;bottom:52px;right:80px;height:46px}
.logo img{height:46px;display:block}
.rule{height:3px;background:#d9b66e;margin-top:30px}
.step{display:flex;gap:30px;align-items:flex-start;padding:52px 0;border-bottom:2px solid #263055}
.num{flex:none;width:76px;height:76px;border:3px solid #d9b66e;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:36px;color:#d9b66e}
.step b{display:block;font-weight:700;font-size:46px;line-height:1.3}
.step span{display:block;font-size:34px;color:#ece8df;margin-top:8px;line-height:1.45}
.grid{position:absolute;left:55px;right:55px;top:290px;display:grid;grid-template-columns:1fr 1fr;column-gap:30px;row-gap:34px}
.card img{width:470px;height:318px;border-radius:10px;display:block;object-fit:cover}
.card b{display:block;font-weight:700;font-size:34px;color:#d9b66e;margin-top:16px}
.card span{display:block;font-size:27px;color:#ece8df;margin-top:6px;line-height:1.4}
.big{font-weight:700;font-size:104px;color:#d9b66e;line-height:1.2;margin-top:10px}
.line{font-size:32px;line-height:1.5;color:#ece8df;margin-top:18px}
.wa{font-weight:700;font-size:46px;margin-top:28px}
.web{font-size:32px;color:#d9b66e;margin-top:10px;direction:ltr;text-align:right;font-weight:500}
</style></head><body><div class="s">"""
TAIL = "</div></body></html>"
LOGO = '<div class="logo"><img src="logo_ar.png"></div>'
NOTE = '<div class="note">تصوّر توضيحي</div>'

def hero_slide(kicker, title, img, sub=None):
    subh = f'<h2>{sub}</h2>' if sub else ''
    return HEAD + f'<div class="top"><div class="kicker">{kicker}</div><h1>{title}</h1>{subh}</div>' \
        + f'<div class="hero"><img src="{img}"><div class="fade"></div>{NOTE}</div>' + TAIL

slides = {}
slides['p1_1'] = hero_slide('طقم العيد من برودا', 'ديكور رمضان يلبس العيد<br>في ليلة واحدة', 'img_ps.jpg')
steps = [('قبل رمضان', 'نركّب ديكور رمضان في مكانه'),
         ('آخر أسبوع من رمضان', 'نضيف طقم العيد في ليلة واحدة،<br>في الوقت الذي يناسبكم'),
         ('بعد العيد', 'نفكّ كل شيء ونعيده إلى مصنعنا')]
st = ''.join(f'<div class="step"><div class="num">{i+1}</div><div><b>{a}</b><span>{b}</span></div></div>' for i, (a, b) in enumerate(steps))
slides['p1_2'] = HEAD + f'<div class="top" style="top:150px"><div class="kicker">طقم العيد</div><h1>كيف يعمل؟</h1><div class="rule"></div>{st}</div>' + LOGO + TAIL
cards = [('t_cres.jpg', 'الهلال', 'لوحة مضيئة «عيدكم مبارك» تحته'),
         ('t_ps.jpg', 'ركن التصوير', 'خلفية جديدة بألوان العيد'),
         ('t_fac.jpg', 'الواجهة', 'لوحة تهنئة مضيئة فوق القوس'),
         ('t_hosp.jpg', 'ركن الضيافة', 'يصير ركن العيديات والحلويات')]
cd = ''.join(f'<div class="card"><img src="{f}"><b>{h}</b><span>{p}</span></div>' for f, h, p in cards)
slides['p1_3'] = HEAD + f'<div class="top"><div class="kicker">طقم العيد</div><h1>ماذا يتغيّر؟</h1></div><div class="grid">{cd}</div>' \
    + '<div class="note" style="left:55px;bottom:40px;text-shadow:none;color:#9aa1b8">تصوّر توضيحي</div>' + LOGO + TAIL
def cta(kicker, title, big, img='img_hosp.jpg'):
    return HEAD + f'<div class="top"><div class="kicker">{kicker}</div><h1>{title}</h1><div class="big">{big}</div>' \
        + '<div class="line">للمولات والمطاعم والكافيهات والمحلات<br>والشركات والجهات الحكومية</div>' \
        + '<div class="rule"></div><div class="wa">واتساب 0594440909</div><div class="web">proda-sa.com</div></div>' \
        + f'<div class="hero" style="height:520px"><img src="{img}" style="height:520px;object-fit:cover"><div class="fade"></div>{NOTE}</div>' + TAIL
slides['p1_4'] = cta('احجز طقم العيد مع ديكور رمضان', 'آخر موعد للحجز', '20 فبراير 2027', 'img_tent.jpg')
slides['p2'] = hero_slide('طقم العيد', 'ركن الضيافة في رمضان<br>ركن العيديات في العيد', 'img_hosp.jpg')
slides['p3'] = hero_slide('للشركات والجهات الحكومية', 'خيمة الغبقة في رمضان<br>مجلس المعايدة في العيد', 'img_tent.jpg')
slides['p4'] = hero_slide('يومان على آخر موعد', 'احجز طقم العيد<br>قبل السبت 20 فبراير', 'img_ps2.jpg')
for k, v in slides.items():
    open(f'{k}.html', 'w').write(v)
print(list(slides))
