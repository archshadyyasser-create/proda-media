"""PRODA group film (parent + Events, Weddings, Art), 1080x1920, VO-timed. Writes index.html."""
import os
D = os.path.dirname(os.path.abspath(__file__))
LOGO = open(os.path.join(D, 'logo.svg.txt')).read()
TOTAL = 32.5
els, js = [], []
n = [0]

def nid(p):
    n[0] += 1
    return f'{p}{n[0]}'

def video(src, s, d, ms=0.0, rate=1.0, push=(1.06, 1.0), origin='50% 50%', z=1, base=1.0):
    """Full-bleed footage clip inside an untimed wrapper that gets a camera move."""
    w, v = nid('w'), nid('v')
    els.append(f'<div id="{w}" class="full" style="z-index:{z};transform-origin:{origin}">'
               f'<video id="{v}" class="clip fullv" src="assets/v/{src}.mp4" muted playsinline data-start="{s}" '
               f'data-duration="{d}" data-media-start="{ms}" data-playback-rate="{rate}" data-track-index="1"></video></div>')
    js.append(f'tl.fromTo("#{w}",{{scale:{push[0]*base}}},{{scale:{push[1]*base},duration:{d},ease:"none"}},{s});')
    return w

def image(src, s, d, cls, z, style=''):
    w, i = nid('w'), nid('i')
    els.append(f'<div id="{w}" class="{cls}" style="z-index:{z};{style}">'
               f'<img id="{i}" class="clip fill" src="assets/p/{src}.jpg" data-start="{s}" data-duration="{d}" data-track-index="2"/></div>')
    return w

def block(html, s, d, z, cls='full', style=''):
    b = nid('b')
    els.append(f'<div id="{b}" class="clip {cls}" data-start="{s}" data-duration="{d}" data-track-index="3" '
               f'style="z-index:{z};{style}">{html}</div>')
    return b

def caption(text, s, d):
    i = nid('c')
    block(f'<div class="cap"><span id="{i}">{text}</span></div>', s, d, 40)
    js.append(f'tl.fromTo("#{i}",{{opacity:0,y:26}},{{opacity:1,y:0,duration:0.32,ease:"expo.out"}},{s});')

def header(en, ar, s, d):
    i = nid('h')
    block(f'<div class="topgrad"></div><div class="hdr" id="{i}"><div class="hen">{en}</div><div class="har">{ar}</div></div>', s, d, 35)
    js.append(f'tl.fromTo("#{i} .hen",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:0.6,ease:"expo.out"}},{s+0.05});')
    js.append(f'tl.fromTo("#{i} .har",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.45,ease:"expo.out"}},{s+0.12});')

def wipe(t):
    js.append(f'tl.fromTo("#wipe",{{x:1100}},{{x:0,duration:0.16,ease:"power2.in"}},{t-0.16});')
    js.append(f'tl.to("#wipe",{{x:-1100,duration:0.2,ease:"power2.out"}},{t});')

def card(src, s, d, z, y, h, rot_in, x_in=1100):
    """Photo card flying in (RTL: from the right), settling, drifting."""
    w = image(src, s, d, 'card', z, f'top:{y}px;height:{h}px')
    js.append(f'tl.fromTo("#{w}",{{x:{x_in},rotation:{rot_in}}},{{x:0,rotation:0,duration:0.38,ease:"expo.out"}},{s});')
    js.append(f'tl.fromTo("#{w}",{{scale:1}},{{scale:1.05,duration:{d},ease:"none"}},{s});')
    return w

# ---------- S1 hook 0-2.2 : fast cuts of all three worlds, line on screen from frame 0
cuts = [('kosha', 0.4), ('sculpt', 0.3), ('booth', 0.9), ('cnc', 0.2), ('archhook', 3.2), ('walk', 0.1)]
t = 0.0
for k, (src, ms) in enumerate(cuts):
    d = 0.37 if k < 5 else 2.2 - t
    video(src, round(t, 2), round(d, 2), ms, push=(1.16, 1.02), base=1.3 if src == 'booth' else 1.0,
          origin='50% 0%' if src == 'booth' else '50% 50%')
    t += d
block('<div class="shade"></div>', 0, 2.2, 20)
block('<div class="big" id="hk1">برودا</div>', 0, 2.2, 30, style='top:600px')
block('<div class="big2" id="hk2">مو شركة وحدة</div>', 0.95, 1.25, 30, style='top:860px')
js.append('tl.fromTo("#hk1",{scale:1.0},{scale:1.08,duration:2.2,ease:"none"},0);')
js.append('tl.fromTo("#hk2",{opacity:0,y:40},{opacity:1,y:0,duration:0.35,ease:"expo.out"},0.95);')
wipe(2.2)

# ---------- S2 family tree 2.2-5.7
S2, E2 = 2.2, 5.7
block(f'<div id="tlogo">{LOGO}</div>', S2, E2 - S2, 30)
js.append(f'tl.fromTo("#tlogo",{{opacity:0,y:-30,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.55,ease:"expo.out"}},{S2+0.05});')
block('<div class="pill" id="mom">الشركة الأم</div>', 2.95, E2 - 2.95, 30, style='top:520px')
js.append('tl.fromTo("#mom",{opacity:0,scale:0.7},{opacity:1,scale:1,duration:0.4,ease:"back.out(2)"},2.95);')
block('<svg id="tree" width="1080" height="1920" viewBox="0 0 1080 1920">'
      '<path id="br0" d="M540 640 L540 730"/>'
      '<path id="br1" d="M540 730 L915 730 L915 800"/>'
      '<path id="br2" d="M540 730 L665 730 L665 800"/>'
      '<path id="br3" d="M540 730 L415 730 L415 800"/>'
      '<path id="br4" d="M540 730 L165 730 L165 800"/></svg>', 3.7, E2 - 3.7, 25)
for k, p in enumerate(['br0', 'br1', 'br2', 'br3', 'br4']):
    js.append(f'tl.fromTo("#{p}",{{strokeDashoffset:600}},{{strokeDashoffset:0,duration:0.45,ease:"power2.inOut"}},{3.72 + (0 if k == 0 else 0.25)});')
# cards: Events right (read first in Arabic), Weddings centre, Art left
for k, (src, en, ar, x, ms) in enumerate([('walk', 'EVENTS', 'برودا إيفنتس', 800, 0), ('kosha', 'WEDDINGS', 'برودا للأفراح', 550, 0),
                                    ('sculpt', 'ART', 'برودا آرت', 300, 0), ('archhook', 'ARCHITECTS', 'برودا آركيتكتس', 50, 2.6)]):
    c, v = ['tcE', 'tcW', 'tcA', 'tcR'][k], nid('v')
    els.append(f'<div id="{c}" class="tcard" style="left:{x}px">'
               f'<video id="{v}" class="clip fill" src="assets/v/{src}.mp4" muted playsinline data-start="4.3" '
               f'data-duration="{E2-4.3}" data-media-start="{ms}" data-playback-rate="1" data-track-index="2"></video>'
               f'<div class="tgrad"></div><div class="ten">{en}</div><div class="tar">{ar}</div></div>')
    js.append(f'tl.fromTo("#{c}",{{opacity:0,y:80,scale:0.85}},{{opacity:1,y:0,scale:1,duration:0.5,ease:"back.out(1.6)"}},{4.40 + 0.13*k});')
    js.append(f'tl.to("#{c}",{{opacity:0,duration:0.01}},{E2});')
js.append('tl.to("#tcE",{scale:1.08,duration:0.3,ease:"power2.out"},5.38);')
js.append('tl.to(["#tcW","#tcA","#tcR"],{opacity:0.35,duration:0.3},5.38);')
wipe(E2)

# ---------- S3 PRODA Events 5.7-10.85
S3, E3 = 5.7, 10.85
video('booth', S3, 1.7, 0.0, push=(1.30, 1.40), origin='50% 0%', z=1)
video('walk', 7.4, 1.1, 0.0, push=(1.08, 1.0), z=1)
video('beams', 8.5, E3 - 8.5, 0.0, rate=0.6, push=(1.0, 1.1), z=1)
block('<div class="shade2"></div>', 8.5, E3 - 8.5, 3)
card('runway-1', 8.5, 0.8, 6, 520, 560, -6)
card('misk-1', 9.3, 0.78, 7, 520, 560, 6)
card('factory-4', 10.08, E3 - 10.08, 8, 520, 560, -6)
block('<div class="botgrad"></div>', S3, E3 - S3, 30)
header('PRODA EVENTS', 'برودا إيفنتس', S3, E3 - S3)
caption('أجنحة المعارض والفعاليات', 6.66, 8.45 - 6.66)
caption('من أول رسمة لين يوم الافتتاح', 8.48, E3 - 0.05 - 8.48)
wipe(E3)

# ---------- S4 PRODA Weddings 10.85-17.75
S4, E4 = 10.85, 17.75
video('kosha', S4, 2.1, 0.0, push=(1.0, 1.12), z=1)
wr = image('m-royal', 12.95, 1.85, 'full', 1, 'transform-origin:50% 50%')
js.append(f'tl.fromTo("#{wr}",{{scale:1.15}},{{scale:1.0,duration:1.85,ease:"none"}},12.95);')
block('<div class="shade2"></div>', 12.95, 1.85, 3)
card('lights', 12.95, 0.62, 6, 520, 560, -6)
card('led', 13.57, 0.62, 7, 520, 560, 6)
card('sound', 14.19, 14.8 - 14.19, 8, 520, 560, -6)
# empty hall -> setup -> final night, wiped right-to-left with a gold edge
h1 = image('m-hall-empty', 14.8, E4 - 14.8, 'full', 1, 'transform-origin:50% 60%')
js.append(f'tl.fromTo("#{h1}",{{scale:1.0}},{{scale:1.1,duration:{E4-14.8},ease:"none"}},14.8);')
h2 = image('m-setup', 16.05, E4 - 16.05, 'full', 2, 'transform-origin:50% 60%')
js.append(f'tl.fromTo("#{h2}",{{clipPath:"inset(0% 0% 0% 100%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"power3.inOut"}},16.05);')
h3 = image('m-final', 16.6, E4 - 16.6, 'full', 3, 'transform-origin:50% 40%')
js.append(f'tl.fromTo("#{h3}",{{clipPath:"inset(0% 0% 0% 100%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"power3.inOut"}},16.6);')
js.append(f'tl.fromTo("#{h3}",{{scale:1.12}},{{scale:1.0,duration:{E4-16.6},ease:"power2.out"}},16.6);')
block('<div class="edge" id="edge1"></div>', 16.05, 0.36, 4)
js.append('tl.fromTo("#edge1",{x:1080},{x:0,duration:0.35,ease:"power3.inOut"},16.05);')
block('<div class="edge" id="edge2"></div>', 16.6, 0.41, 4)
js.append('tl.fromTo("#edge2",{x:1080},{x:0,duration:0.4,ease:"power3.inOut"},16.6);')
block('<div class="botgrad"></div>', S4, E4 - S4, 30)
header('PRODA WEDDINGS', 'برودا للأفراح', S4, E4 - S4)
caption('الكوشة والديكور والإضاءة والصوت', 12.12, 14.78 - 12.12)
caption('نستلم القاعة فاضية', 14.82, 16.07 - 14.82)
caption('ونسلّمك ليلة العمر', 16.09, E4 - 0.05 - 16.09)
wipe(E4)

# ---------- S5 PRODA Art 17.75-22.15
S5, E5 = 17.75, 22.05
video('sculpt', S5, 1.55, 0.2, push=(1.0, 1.1), z=1)
video('beams', 19.3, 0.9, 0.5, push=(1.1, 1.0), z=1)
block('<div class="shade2"></div>', 19.3, 0.9, 3)
for k, (src, rot, x) in enumerate([('wonder-1', -8, 600), ('wonder-3', 0, 330), ('trees-2', 8, 60)]):
    w = image(src, round(19.3 + 0.14*k, 2), round(20.2 - 19.3 - 0.14*k, 2), 'fan', 6 + k, f'left:{x}px')
    js.append(f'tl.fromTo("#{w}",{{y:900,rotation:{rot*3}}},{{y:0,rotation:{rot},duration:0.4,ease:"expo.out"}},{19.3 + 0.14*k});')
video('cnc', 20.2, E5 - 20.2, 0.0, push=(1.15, 1.0), z=1)
block('<div class="botgrad"></div>', S5, E5 - S5, 30)
header('PRODA ART', 'برودا آرت', S5, E5 - S5)
caption('مجسمات ومنحوتات', 18.8, 20.17 - 18.8)
caption('تنصنع بإيدينا في مصنعنا', 20.2, E5 - 0.05 - 20.2)
wipe(E5)

# ---------- S6 PRODA Architects 22.05-26.9
S6, E6 = 22.05, 26.9
video('archhook', S6, 2.85, 0.6, rate=1.2, push=(1.0, 1.08), z=1)
wf = image('arch-factory', 24.9, E6 - 24.9, 'full', 1, 'transform-origin:50% 50%')
js.append(f'tl.fromTo("#{wf}",{{scale:1.15}},{{scale:1.0,duration:{E6-24.9},ease:"none"}},24.9);')
block('<div class="shade2"></div>', 24.9, E6 - 24.9, 3)
card('arch-kitchen', 24.9, 0.65, 6, 520, 560, -6)
card('arch-majlis-classic', 25.55, 0.65, 7, 520, 560, 6)
card('arch-living-modern', 26.2, E6 - 26.2, 8, 520, 560, -6)
block('<div class="botgrad"></div>', S6, E6 - S6, 30)
header('PRODA ARCHITECTS', 'برودا آركيتكتس', S6, E6 - S6)
caption('تشطيبات وديكور وأثاث', 23.3, 25.08 - 23.3)
caption('من العظم لين المفتاح', 25.12, E6 - 0.05 - 25.12)
wipe(E6)

# ---------- S7 one factory 26.9-29.45
S7, E7 = 26.9, 29.45
video('crane', S7, E7 - S7, 0.0, rate=0.9, push=(1.0, 1.1), z=1)
block('<div class="shade3"></div>', S7, E7 - S7, 3)
block('<div class="big3" id="s6a">أربع شركات</div>', 26.94, E7 - 26.94, 30, style='top:560px')
js.append('tl.fromTo("#s6a",{opacity:0,scale:1.2},{opacity:1,scale:1,duration:0.4,ease:"expo.out"},26.94);')
block('<div class="chips"><span id="ch1">إيفنتس</span><span id="ch2">للأفراح</span><span id="ch3">آرت</span><span id="ch4">آركيتكتس</span></div>',
      27.05, E7 - 27.05, 30, style='top:760px')
for k in range(4):
    js.append(f'tl.fromTo("#ch{k+1}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{27.05 + 0.12*k});')
block('<div class="big4" id="s6b">ومصنع واحد في الرياض</div>', 27.89, E7 - 27.89, 30, style='top:930px')
js.append('tl.fromTo("#s6b",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"expo.out"},27.89);')
js.append(f'tl.to(["#s6a","#s6b",".chips span"],{{opacity:0,duration:0.2}},{E7-0.23});')

# ---------- S8 end card 29.45-32.5
S8 = 29.45
block(f'<div id="elogo">{LOGO}</div><div id="erule"></div>'
      '<div class="layer ar" id="esl">من الفكرة للتجربة</div>'
      '<div class="layer en" id="eslen">From idea to experience</div>'
      '<div class="layer en" id="esub">Events · Weddings · Art · Architects</div>'
      '<div class="layer en" id="eurl">proda-sa.com · 0594440909</div>', S8, TOTAL - S8, 30)
js += [f'tl.fromTo("#elogo",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:0.7,ease:"expo.out"}},{S8+0.02});',
       f'tl.fromTo("#erule",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power3.inOut"}},{S8+0.4});',
       f'tl.fromTo("#esl",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5,ease:"expo.out"}},{S8+0.3});',
       f'tl.fromTo("#eslen",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5,ease:"expo.out"}},{S8+0.6});',
       f'tl.fromTo("#esub",{{opacity:0}},{{opacity:1,duration:0.5}},{S8+0.9});',
       f'tl.fromTo("#eurl",{{opacity:0}},{{opacity:1,duration:0.5}},{S8+1.2});']

CSS = """
@font-face { font-family:"Plex Arabic"; src:url("assets/fonts/ibm-plex-sans-arabic-arabic-500-normal.woff2") format("woff2"); font-weight:500; }
@font-face { font-family:"Plex Arabic"; src:url("assets/fonts/ibm-plex-sans-arabic-arabic-300-normal.woff2") format("woff2"); font-weight:300; }
:root { --ground:#0D0D0C; --ink:#F4F1EC; --gold:#C9AB6E; --mute:#A59F94; }
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:1080px; height:1920px; overflow:hidden; background:var(--ground); }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; font-family:Inter,sans-serif; color:var(--ink); background:var(--ground); }
.full { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.fullv, .fill { position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }
.shade { position:absolute; inset:0; background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.55) 30%,rgba(0,0,0,.55) 55%,rgba(0,0,0,.2) 100%); }
.shade2 { position:absolute; inset:0; background:rgba(8,8,7,.62); }
.shade3 { position:absolute; inset:0; background:rgba(8,8,7,.58); }
.topgrad { position:absolute; left:0; top:0; width:1080px; height:720px; background:linear-gradient(180deg,rgba(0,0,0,.88) 0%,rgba(0,0,0,.6) 45%,rgba(0,0,0,0)); }
.botgrad { position:absolute; left:0; top:1380px; width:1080px; height:540px; background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.92) 45%,#000); }
.big { position:absolute; left:0; right:0; text-align:center; font-family:"Plex Arabic"; font-weight:500; font-size:200px; line-height:1; direction:rtl; text-shadow:0 6px 40px rgba(0,0,0,.6); }
.big2 { position:absolute; left:0; right:0; text-align:center; font-family:"Plex Arabic"; font-weight:500; font-size:96px; color:var(--gold); direction:rtl; text-shadow:0 6px 30px rgba(0,0,0,.7); }
.big3 { position:absolute; left:0; right:0; text-align:center; font-family:"Plex Arabic"; font-weight:500; font-size:120px; direction:rtl; }
.big4 { position:absolute; left:0; right:0; text-align:center; font-family:"Plex Arabic"; font-weight:500; font-size:76px; color:var(--gold); direction:rtl; }
.chips { position:absolute; left:0; right:0; display:flex; justify-content:center; gap:16px; direction:rtl; }
.chips span { display:inline-block; font-family:"Plex Arabic"; font-weight:500; font-size:40px; padding:10px 24px; border:2px solid var(--gold); border-radius:60px; color:var(--ink); background:rgba(0,0,0,.35); }
#tlogo { position:absolute; left:290px; top:340px; width:500px; height:102px; }
#tlogo svg, #elogo svg { position:static; width:100%; height:100%; }
.pill { position:absolute; left:50%; margin-left:-170px; width:340px; text-align:center; font-family:"Plex Arabic"; font-weight:500; font-size:46px; padding:10px 0 14px; border:2px solid var(--gold); border-radius:60px; color:var(--gold); direction:rtl; }
#tree { position:absolute; left:0; top:0; }
#tree path { fill:none; stroke:var(--gold); stroke-width:4; stroke-dasharray:600; stroke-dashoffset:600; }
.tcard { position:absolute; top:810px; width:230px; height:400px; border-radius:26px; overflow:hidden; border:2px solid rgba(201,171,110,.8); background:#111; z-index:28; opacity:0; }
.tgrad { position:absolute; left:0; bottom:0; width:100%; height:190px; background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.9)); }
.ten { position:absolute; left:0; right:0; bottom:70px; text-align:center; font-family:Inter; font-weight:600; font-size:19px; letter-spacing:.2em; color:var(--gold); }
.tar { position:absolute; left:0; right:0; bottom:20px; text-align:center; font-family:"Plex Arabic"; font-weight:500; font-size:29px; direction:rtl; }
.hdr { position:absolute; left:0; right:0; top:300px; text-align:center; }
.hen { font-family:Inter; font-weight:600; font-size:30px; letter-spacing:.42em; color:var(--gold); padding-left:.42em; }
.har { font-family:"Plex Arabic"; font-weight:500; font-size:58px; direction:rtl; margin-top:6px; text-shadow:0 4px 24px rgba(0,0,0,.6); }
.cap { position:absolute; left:80px; right:80px; top:1110px; text-align:center; direction:rtl; }
.cap span { display:inline-block; font-family:"Plex Arabic"; font-weight:500; font-size:60px; line-height:1.3; padding:10px 34px 16px; background:rgba(10,10,9,.72); border-radius:18px; }
.card { position:absolute; left:70px; width:940px; }
.fan { position:absolute; top:500px; width:400px; height:600px; transform-origin:50% 100%; }
.card img, .fan img { border-radius:24px; border:3px solid rgba(201,171,110,.9); box-shadow:0 30px 80px rgba(0,0,0,.6); }
.edge { position:absolute; left:0; top:0; width:10px; height:1920px; background:var(--gold); box-shadow:0 0 40px rgba(201,171,110,.9); }
#wipe { position:absolute; left:0; top:0; width:1080px; height:1920px; background:var(--gold); z-index:90; }
.layer { position:absolute; left:0; right:0; text-align:center; }
.en { font-family:Inter; font-weight:500; letter-spacing:.32em; text-transform:uppercase; }
.ar { font-family:"Plex Arabic"; font-weight:500; direction:rtl; }
#elogo { position:absolute; left:160px; top:700px; width:760px; height:154px; }
#erule { position:absolute; left:390px; top:900px; width:300px; height:2px; background:var(--gold); }
#esl { top:930px; font-size:58px; }
#eslen { top:1030px; font-size:28px; color:var(--ink); }
#esub { top:1100px; font-size:26px; color:var(--gold); }
#eurl { top:1190px; font-size:26px; color:var(--mute); letter-spacing:.2em; }
"""

html = f"""<!doctype html>
<html lang="ar">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
{chr(10).join(els)}
<div id="wipe"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.set("#wipe",{{x:1100}},0);
{chr(10).join(js)}
tl.to({{}},{{duration:0.01}},{TOTAL-0.01});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
open(os.path.join(D, 'index.html'), 'w').write(html)
print('ok', len(els), 'elements', len(js), 'tweens')
