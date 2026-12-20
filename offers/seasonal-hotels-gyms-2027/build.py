"""One-page offers (A4, AR + EN): fitness wall art for gyms; seasonal decor for hotels (full, and a Makkah/Madinah version
with Ramadan and Eid only). Writes <doc>_<lang>.html; render.js prints them to PDF."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

DOCS = {
 'gyms': dict(
  file='PRODA-Fitness-Wall-Art-2027', grid='g4',
  imgs=['gym1.jpg', 'gym2.jpg', 'gym3.jpg', 'gym4.jpg'],
  ar=dict(tag='فن الجدران للأندية الرياضية',
   h1='جدار ناديك ممكن يصير<br>أول شي يتصوّر معه المشترك.',
   sub='مجسمات بارزة وجدران مضيئة ومرايا مصممة للأندية الرياضية، نصممها على هوية ناديك،<br>ونصنعها ونركّبها من مصنعنا بالرياض بمساحة ٣٬٥٠٠ م².',
   caps=['مجسم بارز لمنطقة الأوزان', 'جدار الأوزان والإضاءة', 'جدار حركة لأندية السيدات', 'مرآة بإطار نحتي'],
   note='تصوّر توضيحي من مقترحاتنا للأندية الرياضية.',
   items_h='أربع مجموعات لناديك',
   items=[('مجموعة القوة', 'أشكال بارزة لأندية الرجال ومناطق الأوزان.'),
          ('مجموعة الحركة', 'جدران بإضاءة دافئة لأندية السيدات وصالات الكارديو.'),
          ('مرايا مصممة', 'مرايا بإطارات نحتية لمناطق التمدد والمداخل.'),
          ('قطع الاستقبال', 'قطعة فنية في الاستقبال تصنع أول انطباع.')],
   box='خطواتنا: معاينة الموقع ومقاس الجدار، ثم تصميم ثلاثي الأبعاد على هوية ناديك، ثم التصنيع في مصنعنا، ثم التركيب في الموقع.',
   cta1='لأندية الرجال والسيدات والاستوديوهات.',
   cta2='أرسل لنا مقاس الجدار وهوية ناديك، ونرتّب لك زيارة لمصنعنا في الرياض.'),
  en=dict(tag='Fitness wall art',
   h1='Your club wall could be the first thing<br>members take a photo with.',
   sub='Sculpted reliefs, illuminated feature walls and custom mirrors for fitness clubs, designed around your club identity, then made and installed from our 3,500\u00a0m\u00b2 factory in Riyadh.',
   caps=['Relief for the free-weight zone', 'Weights and light wall', 'Motion wall for ladies\u2019 clubs', 'Mirror in a sculpted frame'],
   note='Concept visuals from our proposals for fitness clubs.',
   items_h='Four collections for your club',
   items=[('Strength', 'Bold reliefs for men\u2019s clubs and free-weight zones.'),
          ('Motion', 'Warm-lit walls for ladies\u2019 clubs and cardio areas.'),
          ('Feature mirrors', 'Sculpted-frame mirrors for stretching areas and entrances.'),
          ('Arrival pieces', 'One art piece at reception for the first impression.')],
   box='How we work: a site survey and wall measurements, a 3D design around your club identity, fabrication in our factory, then installation on site.',
   cta1='For men\u2019s and ladies\u2019 clubs and studios.',
   cta2='Send us the wall size and your club identity, and we will arrange a visit to our factory in Riyadh.')),
 'hotels': dict(
  file='PRODA-Hotels-Seasonal-Decor-2027', grid='g2',
  imgs=['h_ram_lobby.jpg', 'h_ram_roof.jpg', 'h_fd_corner.jpg', 'h_eid.jpg'],
  ar=dict(tag='ديكور المواسم للفنادق ٢٠٢٧',
   h1='رمضان ويوم التأسيس والعيد..<br>فندقك جاهز لكل موسم.',
   sub='نصمّم ونصنع ونركّب ديكور المواسم في البهو والمداخل والمطاعم والأسطح، من مصنعنا بالرياض بمساحة ٣٬٥٠٠ م²، ونفكّه بعد الموسم.',
   caps=['رمضان: هلال وجلسة في البهو', 'رمضان: جلسة سحور على السطح', 'يوم التأسيس: ركن نجدي', 'العيد: جلسة استقبال'],
   note='تصوّر توضيحي من كتالوجات برودا ٢٠٢٧.',
   items_h='وش نجهز في فندقك؟',
   items=[('البهو والمداخل', 'أهلّة وفوانيس وأقواس مضيئة.'),
          ('خيمة وجلسات', 'للإفطار والسحور والغبقة، ومن مستودعنا ٤٬٠٠٠ قطعة أثاث.'),
          ('ركن تصوير', 'قطعة يتصوّر عندها ضيوفك ويشاركونها.'),
          ('يوم التأسيس', 'ركن أو واجهة بطابع نجدي في البهو.')],
   box='رمضان يبدأ ٨ فبراير ٢٠٢٧ تقريبًا، ويوم التأسيس ٢٢ فبراير (١٥ رمضان). آخر موعد لحجز ديكور رمضان ٢٠ يناير، ويوم التأسيس ٣١ يناير.',
   cta1='للفنادق والمنتجعات في كل المملكة.',
   cta2='أرسل لنا صور المساحات ومقاساتها، ونرتّب معك اجتماعًا أو زيارة لمصنعنا في الرياض.'),
  en=dict(tag='Seasonal decor for hotels 2027',
   h1='Ramadan, Founding Day and Eid:<br>your hotel ready for every season.',
   sub='We design, make and install seasonal decor for lobbies, entrances, restaurants and rooftops from our 3,500\u00a0m\u00b2 factory in Riyadh, and take it down after the season.',
   caps=['Ramadan: lobby crescent and majlis', 'Ramadan: rooftop suhoor seating', 'Founding Day: Najdi corner', 'Eid: welcome lounge'],
   note='Concept visuals from the PRODA 2027 catalogues.',
   items_h='What we set up in your hotel',
   items=[('Lobby and entrances', 'Crescents, lanterns and illuminated arches.'),
          ('Tents and seating', 'For iftar, suhoor and ghabga, from our 4,000 furniture pieces.'),
          ('Photo spot', 'A piece your guests photograph and share.'),
          ('Founding Day', 'A Najdi-style corner or facade in the lobby.')],
   box='Ramadan is expected to begin on 8 February 2027, and Founding Day is 22 February (15 Ramadan). Ramadan decor bookings close on 20 January, Founding Day on 31 January.',
   cta1='For hotels and resorts across the Kingdom.',
   cta2='Send us photos and sizes of your spaces, and we will arrange a meeting or a visit to our factory in Riyadh.')),
}
# Makkah and Madinah version: Ramadan and Eid only (as in the 20 Dec mall emails to Makkah centres).
import copy
h2 = copy.deepcopy(DOCS['hotels'])
h2['file'] = 'PRODA-Hotels-Ramadan-Eid-2027'
h2['imgs'] = ['h_ram_lobby.jpg', 'h_ram_roof.jpg', 'h_ram_lift.jpg', 'h_eid.jpg']
h2['ar'].update(tag='ديكور رمضان والعيد للفنادق ٢٠٢٧', h1='رمضان والعيد..<br>فندقك جاهز للموسمين.',
  caps=['رمضان: هلال وجلسة في البهو', 'رمضان: جلسة سحور على السطح', 'رمضان: هلال عند المصاعد', 'العيد: جلسة استقبال'],
  box='رمضان يبدأ ٨ فبراير ٢٠٢٧ تقريبًا، وآخر موعد لحجز ديكوره ٢٠ يناير.', cta1='للفنادق في مكة المكرمة والمدينة المنورة.')
h2['ar']['items'][3] = ('العيد', 'جلسات واستقبال وركن تصوير بطابع العيد.')
h2['en'].update(tag='Ramadan and Eid decor for hotels 2027', h1='Ramadan and Eid:<br>your hotel ready for both seasons.',
  caps=['Ramadan: lobby crescent and majlis', 'Ramadan: rooftop suhoor seating', 'Ramadan: crescent at the lifts', 'Eid: welcome lounge'],
  box='Ramadan is expected to begin on 8 February 2027, and Ramadan decor bookings close on 20 January.', cta1='For hotels in Makkah and Madinah.')
h2['en']['items'][3] = ('Eid', 'Seating, welcome areas and an Eid photo spot.')
DOCS['hotels_haram'] = h2

CSS = open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()

def page(key, L):
    d = DOCS[key]; t = d[L]
    figs = ''.join(f'<figure><img src="img/{i}"><figcaption>{c}</figcaption></figure>' for i, c in zip(d['imgs'], t['caps']))
    items = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['items'])
    box = f'<div class="box">{t["box"]}</div>' if t['box'] else ''
    wa, addr = ('واتساب', 'المصنع: حي السلي، الرياض') if L == 'ar' else ('WhatsApp', 'Factory: Al Sulay, Riyadh')
    return f"""<!doctype html><html lang="{L}" dir="{'rtl' if L == 'ar' else 'ltr'}"><head><meta charset="utf-8">
<title>{d['file']}</title><style>{CSS}</style></head><body><div class="page" data-doc="{key}">
<div class="top"><img src="img/logo.svg" alt="PRODA"><div class="tag">{t['tag']}</div></div>
<h1>{t['h1']}</h1><p class="sub">{t['sub']}</p>
<div class="{d['grid']}">{figs}</div><p class="note">{t['note']}</p>
<h2>{t['items_h']}</h2><div class="items">{items}</div>{box}
<div class="cta"><p>{t['cta1']}</p><p>{t['cta2']}</p></div>
<div class="foot"><div><div class="wa">{wa} <bdi dir="ltr">059 444 0909</bdi></div>
<div class="mail"><bdi dir="ltr">info@proda-sa.com · proda-sa.com</bdi></div></div><div class="addr">{addr}</div></div>
</div></body></html>"""

if __name__ == '__main__':
    for key in DOCS:
        for L in ('ar', 'en'):
            open(os.path.join(HERE, f'{key}_{L}.html'), 'w', encoding='utf-8').write(page(key, L))
    print('ok')
