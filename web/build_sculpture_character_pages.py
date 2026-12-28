#!/usr/bin/env python3
"""Build /sculptures/ and /character/ pages (AR + EN) for proda-sa.com.

Idea approved by Shady 28 Dec 2026 (ideas/LOG.md). Reuses the live /malls/ page
(head, CSS, header) as the template so the new pages match the site exactly.

Usage: build_sculpture_character_pages.py <live_malls_en.html> <live_malls_ar.html> <out_public_dir>
Output: <out>/sculptures/index.html, <out>/ar/sculptures/index.html,
        <out>/character/index.html, <out>/ar/character/index.html
Images it expects in <out>/assets/s/ and <out>/assets/c/ (made from PRODA's own factory
reels and the Dal renders), PDFs in <out>/files/character/.
"""
import json, re, sys, urllib.parse
from html import escape

en_t, ar_t, out = sys.argv[1], sys.argv[2], sys.argv[3]
WA = "966594440909"


def parts(path):
    s = open(path, encoding="utf-8").read()
    style = re.search(r"<style>.*?</style>", s, re.S).group(0)
    header = re.search(r"<header.*?</header>", s, re.S).group(0)
    return style, header


EXTRA_CSS = """<style>
.sh{display:grid;grid-template-columns:3fr 2fr;gap:clamp(14px,1.6vw,24px);margin-top:clamp(10px,2vw,30px)}.sh img{width:100%;height:100%;object-fit:cover;border-radius:10px}
.st{padding-block:var(--sec,90px) 0}.st h2,.fq h2{font-size:clamp(30px,3.6vw,54px);max-width:22ch}.st .stp{color:var(--soft);font-size:18px;max-width:58ch;margin-top:12px}
.sg{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(16px,1.8vw,28px);margin-top:30px}.sg img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}
.sg b{display:block;font-size:clamp(19px,1.5vw,23px);margin-top:14px;line-height:1.35}.sg p{color:var(--soft);font-size:16.5px;margin-top:6px;line-height:1.55}.sg .n{color:var(--gold);font-size:15px;display:block;margin-top:14px}
.fq{padding-block:var(--sec,90px) 0}.fq dl{margin-top:26px;max-width:72ch}.fq dt{font-size:clamp(19px,1.5vw,22px);font-weight:600;margin-top:26px;line-height:1.4}.fq dd{color:var(--soft);font-size:17px;margin:8px 0 0;line-height:1.65}
.fq a,.mc p a{color:var(--gold);text-decoration:underline;text-underline-offset:5px}
.cg{display:grid;grid-template-columns:repeat(2,1fr);gap:clamp(18px,2vw,32px);margin-top:30px}.cg img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:10px}
.cg b{display:block;font-size:clamp(21px,1.8vw,28px);margin-top:14px}.cg p{color:var(--soft);font-size:17px;margin-top:6px;line-height:1.6}
.dl{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}
.cp{color:var(--soft);font-size:14px;padding-bottom:40px;max-width:80ch}
@media(max-width:900px){.sg{grid-template-columns:1fr 1fr}.sh{grid-template-columns:1fr}}
@media(max-width:620px){.sg,.cg{grid-template-columns:1fr}.sh img:nth-child(2){display:none}}
.st0{padding-top:clamp(28px,4vw,60px)}
</style>"""


def head(lang, title, desc, canon_en, canon_ar, og_img, style, ld):
    canon = canon_ar if lang == "ar" else canon_en
    icon = "../../assets/icon.svg" if lang == "ar" else "../assets/icon.svg"
    css = "../../assets/style.css" if lang == "ar" else "../assets/style.css"
    d = "rtl" if lang == "ar" else "ltr"
    return (
        f'<!DOCTYPE html>\n<html lang="{lang}" dir="{d}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        f"<title>{escape(title)}</title><meta name=\"description\" content=\"{escape(desc)}\">"
        f'<link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="{canon_en}">'
        f'<link rel="alternate" hreflang="ar" href="{canon_ar}"><link rel="alternate" hreflang="x-default" href="{canon_en}">'
        '<meta name="theme-color" content="#0c0b0a">'
        f'<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">'
        f'<meta property="og:image" content="{og_img}"><meta property="og:url" content="{canon}">'
        f'<link rel="icon" href="{icon}" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700&display=swap">'
        f'<link rel="stylesheet" href="{css}">{style}{EXTRA_CSS}'
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>\n'
    )


def nav(header, lang, other_href, other_label, home_href, home_label):
    return re.sub(r"<nav>.*?</nav>", f'<nav><a href="{home_href}">{home_label}</a><a href="{other_href}">{other_label}</a></nav>', header, flags=re.S)


def wa(text):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(text)


def faq_ld(items, url, name, desc):
    return {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Service", "name": name, "description": desc, "url": url, "areaServed": "SA",
             "provider": {"@type": "LocalBusiness", "name": "PRODA", "url": "https://proda-sa.com/", "telephone": "+966594440909",
                          "address": {"@type": "PostalAddress", "streetAddress": "2732 Ahmad Ibn Basaam St, Al Sulay", "addressLocality": "Riyadh", "postalCode": "14273", "addressCountry": "SA"}}},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]},
        ],
    }


# Real projects already shown on the live /malls/ page (same captions); snowman left out on purpose.
BUILT = {
    "ar": [("b-chair", 688, 556, 1.237, "الكرسي العملاق، 7 م", "افتتاح مول أثاث"),
           ("b-gate", 688, 307, 2.241, "بوابة الزهور، 8 × 8 م", "بوليفارد جاردن، الطائف"),
           ("b-trees", 856, 589, 1.453, "أشجار الزهور، حتى 3.5 م", "الهدا، الطائف"),
           ("b-face", 441, 656, 0.672, "وجوه الأشجار، حتى 6 م", "وندر جاردن، بوليفارد الرياض"),
           ("b-horse", 691, 559, 1.236, "جدارية الحصان", "نحت بارز بتشطيب معدني"),
           ("b-run", 900, 675, 1.333, "طائرة المدخل", "رن واي · 2024")],
    "en": [("b-chair", 688, 556, 1.237, "Giant chair, 7 m", "Furniture mall opening"),
           ("b-gate", 688, 307, 2.241, "Flower gate, 8 × 8 m", "Boulevard Garden, Taif"),
           ("b-trees", 856, 589, 1.453, "Blossom trees, up to 3.5 m", "Al Hada, Taif"),
           ("b-face", 441, 656, 0.672, "Tree faces, up to 6 m", "Wonder Garden, Boulevard Riyadh"),
           ("b-horse", 691, 559, 1.236, "Horse relief", "Relief carving, metallic finish"),
           ("b-run", 900, 675, 1.333, "Entrance aircraft", "Runway · 2024")],
}


def built_section(lang, up):
    rows = BUILT[lang]
    h = "عناصر نفّذناها" if lang == "ar" else "Pieces we have built"
    p = "صور حقيقية من مشاريعنا" if lang == "ar" else "Real photos from our projects"
    figs = "".join(
        f'<figure style="--r:{r}"><img src="{up}assets/m/{f}.webp" width="{w}" height="{hh}" alt="{escape(t)}" loading="lazy"><figcaption><b>{escape(t)}</b><small>{escape(c)}</small></figcaption></figure>'
        for f, w, hh, r, t, c in rows)
    return f'<section class="mb"><div class="wrap"><h2>{h}</h2><p class="mbp">{p}</p><div class="mr">{figs}</div></div></section>'


def steps(lang, up, items, title, sub):
    cards = "".join(
        f'<div><img src="{up}assets/{img}" width="1080" height="806" alt="{escape(b)}" loading="lazy"><span class="n">{i+1:02d}</span><b>{escape(b)}</b><p>{escape(t)}</p></div>'
        for i, (img, b, t) in enumerate(items))
    return f'<section class="wrap st"><h2>{title}</h2><p class="stp">{sub}</p><div class="sg">{cards}</div></section>'


def faq(lang, items):
    h = "أسئلة نسمعها كثير" if lang == "ar" else "Questions we hear a lot"
    body = "".join(f"<dt>{escape(q)}</dt><dd>{a}</dd>" for q, a in items)
    return f'<section class="wrap fq"><h2>{h}</h2><dl>{body}</dl></section>'


def cta(lang, h, p, wa_text):
    lab = "كلّمونا واتساب" if lang == "ar" else "WhatsApp us"
    return (f'<section class="wrap mc"><h2>{h}</h2><p>{p}</p><div class="ro">'
            f'<a class="btn g" href="{wa(wa_text)}">{lab} <span dir="ltr">059 444 0909</span></a>'
            '<a class="btn o" href="mailto:info@proda-sa.com" dir="ltr">info@proda-sa.com</a></div></section>')


def footer(lang):
    t = ("جميع التصاميم والصور في هذه الصفحة ملك لبرودا، ولا يجوز نسخها أو استخدامها بدون إذن مكتوب منها."
         if lang == "ar" else
         "All designs and images on this page are the property of PRODA and may not be copied or used without PRODA's written permission.")
    return f'<div class="wrap"><p class="cp">© 2026 PRODA. {t}</p></div></main></body></html>\n'


def write(path, html):
    import os
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)
    print("wrote", path, len(html))


style_en, header_en = parts(en_t)
style_ar, header_ar = parts(ar_t)
B = "https://proda-sa.com"

# ---------------- Sculptures ----------------
S_EN, S_AR = f"{B}/sculptures/", f"{B}/ar/sculptures/"
s = {
 "ar": dict(
  title="مصنع مجسمات في الرياض | برودا",
  desc="مجسمات فوم وفايبر جلاس وحديد بأي مقاس للمولات والمطاعم والمحلات والشركات والجهات الحكومية، نصممها ونصنعها في مصنعنا بالرياض ونركّبها في كل مناطق المملكة.",
  h1="مصنع مجسمات في الرياض: نصمّم المجسم، ونصنعه، ونركّبه",
  lead="مجسمات فوم وفايبر جلاس وحديد بأي مقاس، للمولات والمطاعم والكافيهات والمحلات والشركات والجهات الحكومية. التصميم والتصنيع في مصنعنا بحي السلي في الرياض، والتركيب عندك في أي منطقة بالمملكة.",
  st_t="من البلوك للمجسم، في مصنع واحد", st_p="هذي مراحلنا الفعلية، وكل الصور من داخل مصنعنا.",
  steps=[("s/boots.webp", "قص البلوك", "نحوّل التصميم لملف ونقص بلوك الفوم بالمكينة على المقاس الحقيقي."),
         ("s/byhand.webp", "نحت وتنعيم باليد", "المكينة تعطي الشكل، وفريقنا يكمّل التفاصيل طبقة فوق طبقة."),
         ("s/spray.webp", "تقوية ودهان", "معجون وصنفرة، بعدها تقوية بالفايبر جلاس أو طبقة حماية، ثم الدهان."),
         ("s/wide.webp", "تجهيز وتركيب", "نجهّز القطعة في المصنع، ننقلها ونركّبها في موقعك، وللمولات نركّب بعد الإغلاق.")],
  faq=[("من أي مواد تصنعون المجسمات؟", "غالبًا فوم عالي الكثافة منحوت، وفوقه فايبر جلاس أو طبقة تقوية ودهان، ومع المجسمات الكبيرة هيكل حديد من الداخل. نختار الخامة حسب المكان والحجم."),
       ("تنفع داخل المكان ولا برّا؟", "الاثنين. نحدد التقوية والدهان حسب الموقع: داخل مول أو مكتب، أو في الشارع وتحت الشمس."),
       ("كم ياخذ وقت؟", "يعتمد على الحجم والتفاصيل. نعطيك جدول التصنيع والتركيب مع عرض السعر، وقبل المواسم نحجز المواعيد بدري."),
       ("كم سعر المجسم؟", "السعر حسب التصميم والمقاس، فما عندنا قائمة أسعار. أرسل لنا الفكرة والمقاس على الواتساب، ونرجع لك بتصور وسعر."),
       ("تقدرون تصنعون شخصية براندنا أو مجسم للوجو؟", 'نعم، ونقدر كمان نصمم لمكانك شخصية كاملة، نحرّكها في محتوى قصير ونصنعها مجسم. شوف <a href="../character/">شخصية لمكانك</a>.'),
       ("توصلون برّا الرياض؟", "نعم. نصنع في مصنعنا بالرياض، وننقل ونركّب في كل مناطق المملكة."),
       ("أقدر أزور المصنع؟", "أكيد. رتّب معنا موعد على الواتساب وتعال شوف الشغل بعينك في حي السلي.")],
  cta_h="عندك فكرة مجسم؟ نحوّلها لتصميم بمقاس مكانك", cta_p="أرسل صورة المكان والمقاس التقريبي والفكرة على الواتساب، أو زورنا في المصنع بحي السلي في الرياض.",
  wa="السلام عليكم برودا، شفت صفحة المجسمات في موقعكم. المجسم اللي أبيه: ",
  home="الموقع الرئيسي", other="English"),
 "en": dict(
  title="Sculpture factory in Riyadh | PRODA",
  desc="Foam, fibreglass and steel sculptures in any size for malls, restaurants, shops, companies and government, designed and made in our Riyadh factory and installed anywhere in Saudi Arabia.",
  h1="A sculpture factory in Riyadh: we design it, make it and install it",
  lead="Foam, fibreglass and steel sculptures in any size, for malls, restaurants, cafés, shops, companies and government entities. Designed and made in our factory in Al Sulay, Riyadh, and installed wherever you are in Saudi Arabia.",
  st_t="From a block to a sculpture, under one roof", st_p="These are our real stages, and every photo is from inside our factory.",
  steps=[("s/boots.webp", "Cutting the block", "Your design becomes a file, and the machine cuts the foam block at full size."),
         ("s/byhand.webp", "Carved and smoothed by hand", "The machine gives the shape; our team finishes the detail, layer by layer."),
         ("s/spray.webp", "Coating and paint", "Filler and sanding, then a fibreglass or protective coat, then paint."),
         ("s/wide.webp", "Ready and installed", "We prepare the piece in the factory, deliver and install it; in malls we install after closing.")],
  faq=[("What are your sculptures made of?", "Usually carved high-density foam with a fibreglass or protective coat and paint, and a steel frame inside large pieces. We choose the material for the place and the size."),
       ("Indoors or outdoors?", "Both. We set the coating and paint for the site: inside a mall or office, or outside in the sun."),
       ("How long does it take?", "It depends on size and detail. You get the fabrication and installation schedule with the quote; before the seasons, book early."),
       ("How much does a sculpture cost?", "It is priced by design and size, so there is no price list. Send us the idea and size on WhatsApp and we come back with a concept and a price."),
       ("Can you make our brand character or a logo sculpture?", 'Yes, and we can also design a full character for your venue, animate it in short content and build it as a sculpture. See <a href="../character/">A character for your venue</a>.'),
       ("Do you work outside Riyadh?", "Yes. We make everything in our Riyadh factory and deliver and install across Saudi Arabia."),
       ("Can I visit the factory?", "Of course. Book a time on WhatsApp and see the work for yourself in Al Sulay.")],
  cta_h="Have an idea for a sculpture? We turn it into a design for your space", cta_p="Send a photo of the space, a rough size and your idea on WhatsApp, or visit our factory in Al Sulay, Riyadh.",
  wa="Hello PRODA, I saw the sculptures page on your website. The piece I have in mind: ",
  home="Main site", other="العربية"),
}

for lang in ("ar", "en"):
    c = s[lang]
    up = "../../" if lang == "ar" else "../"
    style, header = (style_ar, header_ar) if lang == "ar" else (style_en, header_en)
    hdr = nav(header, lang, "../../sculptures/" if lang == "ar" else "../ar/sculptures/", c["other"], up + ("ar/" if lang == "ar" else ""), c["home"])
    ld = faq_ld(c["faq"], S_AR if lang == "ar" else S_EN, c["title"].split(" | ")[0], c["desc"])
    html = head(lang, c["title"], c["desc"], S_EN, S_AR, f"{B}/assets/s/face.webp", style, ld) + hdr
    html += (f'<main><div class="wrap mt"><h1>{c["h1"]}</h1><p>{c["lead"]}</p>'
             f'<div class="sh"><img src="{up}assets/s/face.webp" width="1080" height="806" alt="{escape(c["h1"])}">'
             f'<img src="{up}assets/s/arm.webp" width="1080" height="806" alt="" loading="lazy"></div></div>')
    html += steps(lang, up, c["steps"], c["st_t"], c["st_p"])
    html += built_section(lang, up)
    html += faq(lang, c["faq"])
    html += cta(lang, c["cta_h"], c["cta_p"], c["wa"])
    html += footer(lang)
    write(f"{out}/{'ar/' if lang == 'ar' else ''}sculptures/index.html", html)

# ---------------- Character ----------------
C_EN, C_AR = f"{B}/character/", f"{B}/ar/character/"
ch = {
 "ar": dict(
  title="شخصية لمكانك: تصميم وأنيميشن ومجسم | برودا",
  desc="نصمم لمولك أو براندك أو جهتك شخصية خاصة، نحرّكها في محتوى قصير، ونصنعها مجسم حقيقي بأي مقاس مع نسخة لكل موسم، من مصنعنا بالرياض.",
  h1="شخصية لمكانك: نصممها، نحرّكها، ونصنعها مجسم",
  lead="كثير من الأماكن اللي يتذكرها الناس لها شخصية يعرفونها بالاسم ويتصورون معها. نصمم لمولك أو براندك أو جهتك شخصيته الخاصة، من الرسم إلى المجسم الحقيقي.",
  cards=[("c/o1_gold.webp", "١. التصميم", "نطلع الشخصية من هوية مكانك وألوانه، باسم وشكل يعلق في الذاكرة."),
         ("c/escape.webp", "٢. الأنيميشن والمحتوى", "حلقات قصيرة وحركة مميزة لحساباتك، ومعها بصمة صوتية لو حبيت."),
         ("s/boots.webp", "٣. المجسم الحقيقي", "نصنعها بأي مقاس من الفوم والفايبر جلاس والحديد، ونقدر نجهّز لها وجه شاشة يعرض تعابيرها."),
         ("c/o3_lantern.webp", "٤. نسخة لكل موسم", "رمضان ويوم التأسيس والعيد: نفس الشخصية بلبس الموسم.")],
  dal_t="جرّبناها على نفسنا أول: دال",
  dal_p="«دال» طلع من حرف D في شعار برودا، وصار له حلقات ورقصة على لحن عود من بصمتنا الصوتية، ومجسمه الحقيقي ينصنع الحين في مصنعنا بالرياض، ووجهه شاشة.",
  dl="حمّل ملف العرض", dl_other="English",
  faq=[("لمين الخدمة؟", "للمولات والبراندات والجهات الحكومية ومراكز الترفيه، وأي مكان يبي وجه يتعرف عليه الناس."),
       ("وش تشمل؟", "تصميم الشخصية، والأنيميشن والمحتوى القصير، والمجسم الحقيقي، والنسخ الموسمية. تقدر تاخذها كاملة أو جزء منها."),
       ("من أي مواد المجسم؟", "فوم منحوت وفايبر جلاس وهيكل حديد، والمقاس حسب مكانك."),
       ("كم السعر؟", "حسب ما تختار من الخدمة ومقاس المجسم. كلّمنا على الواتساب ونرسل لك تصور وعرض.")],
  cta_h="خلّ لمكانك وجه يعرفه الناس", cta_p='أرسل لنا اسم المكان وهويته على الواتساب، أو زورنا في المصنع بحي السلي. وللمجسمات بشكل عام شوف <a href="../sculptures/">مصنع المجسمات</a>.',
  wa="السلام عليكم برودا، شفت صفحة «شخصية لمكانك» في موقعكم. المكان: ",
  home="الموقع الرئيسي", other="English"),
 "en": dict(
  title="A character for your venue: design, animation and sculpture | PRODA",
  desc="We design a character of its own for your mall, brand or entity, animate it in short content and build it as a real sculpture in any size, with a version for every season, from our Riyadh factory.",
  h1="A character for your venue: designed, animated and built",
  lead="Many of the places people remember have a character they know by name and take photos with. We design one for your mall, brand or entity, from the first sketch to the real sculpture.",
  cards=[("c/o1_gold.webp", "1. Design", "We draw the character from your identity and colours, with a name and a shape people remember."),
         ("c/escape.webp", "2. Animation and content", "Short episodes and a signature move for your channels, with a sound signature if you want one."),
         ("s/boots.webp", "3. The real sculpture", "Built in any size from foam, fibreglass and steel, with an optional screen face that shows its expressions."),
         ("c/o3_lantern.webp", "4. A version for every season", "Ramadan, Founding Day and Eid: the same character, dressed for the season.")],
  dal_t="We tried it on ourselves first: Dal",
  dal_p="Dal stepped out of the D in the PRODA logo. He has short episodes, a dance set to an oud tune from our sound signature, and his real sculpture is being built in our Riyadh factory, with a screen for a face.",
  dl="Download the offer", dl_other="العربية",
  faq=[("Who is it for?", "Malls, brands, government entities and entertainment centres: any place that wants a face people recognise."),
       ("What does it include?", "Character design, animation and short content, the real sculpture and the seasonal versions. Take all of it or only the part you need."),
       ("What is the sculpture made of?", "Carved foam, fibreglass and a steel frame, sized for your space."),
       ("How much does it cost?", "It depends on the parts you choose and the size of the sculpture. Message us on WhatsApp and we send a concept and an offer.")],
  cta_h="Give your venue a face people know", cta_p='Send us your venue\'s name and identity on WhatsApp, or visit our factory in Al Sulay. For sculptures in general, see our <a href="../sculptures/">sculpture factory</a>.',
  wa="Hello PRODA, I saw the character page on your website. Our venue: ",
  home="Main site", other="العربية"),
}

for lang in ("ar", "en"):
    c = ch[lang]
    up = "../../" if lang == "ar" else "../"
    style, header = (style_ar, header_ar) if lang == "ar" else (style_en, header_en)
    hdr = nav(header, lang, "../../character/" if lang == "ar" else "../ar/character/", c["other"], up + ("ar/" if lang == "ar" else ""), c["home"])
    ld = faq_ld(c["faq"], C_AR if lang == "ar" else C_EN, c["title"].split(" | ")[0], c["desc"])
    html = head(lang, c["title"], c["desc"], C_EN, C_AR, f"{B}/assets/c/o1_gold.webp", style, ld) + hdr
    pdf_main = f"{up}files/character/PRODA-Character-Offer-2027-{'AR' if lang == 'ar' else 'EN'}.pdf"
    pdf_other = f"{up}files/character/PRODA-Character-Offer-2027-{'EN' if lang == 'ar' else 'AR'}.pdf"
    cards = "".join(f'<div><img src="{up}assets/{img}" width="820" height="820" alt="{escape(b)}" loading="lazy"><b>{escape(b)}</b><p>{escape(t)}</p></div>' for img, b, t in c["cards"])
    html += (f'<main><div class="wrap mt"><h1>{c["h1"]}</h1><p>{c["lead"]}</p>'
             f'<div class="dl"><a class="btn g" href="{pdf_main}" download>{c["dl"]} <small dir="ltr">PDF</small></a>'
             f'<a class="btn o" href="{pdf_other}" download>{c["dl_other"]}</a></div></div>'
             f'<section class="wrap st st0"><div class="cg">{cards}</div></section>'
             f'<section class="mb"><div class="wrap"><h2>{c["dal_t"]}</h2><p class="mbp">{c["dal_p"]}</p>'
             f'<div class="mr"><figure style="--r:1"><img src="{up}assets/c/o2_najdi.webp" width="820" height="820" alt="" loading="lazy"></figure>'
             f'<figure style="--r:1"><img src="{up}assets/c/o4_led.webp" width="820" height="820" alt="" loading="lazy"></figure>'
             f'<figure style="--r:1.34"><img src="{up}assets/s/wide.webp" width="1080" height="806" alt="" loading="lazy"></figure></div></div></section>')
    html += faq(lang, c["faq"])
    html += cta(lang, c["cta_h"], c["cta_p"], c["wa"])
    html += footer(lang)
    write(f"{out}/{'ar/' if lang == 'ar' else ''}character/index.html", html)
