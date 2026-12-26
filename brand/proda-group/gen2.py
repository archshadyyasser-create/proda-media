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
    js.append(f'tl.fromTo("#wipe",{{x:1100}},{{x:0,duration:0.12,ease:"power2.in"}},{t-0.12});')
    js.append(f'tl.to("#wipe",{{x:-1100,duration:0.16,ease:"power2.out"}},{t});')

def card(src, s, d, z, y, h, rot_in, x_in=1100):
    """Photo card flying in (RTL: from the right), settling, drifting."""
    w = image(src, s, d, 'card', z, f'top:{y}px;height:{h}px')
    js.append(f'tl.fromTo("#{w}",{{x:{x_in},rotation:{rot_in}}},{{x:0,rotation:0,duration:0.38,ease:"expo.out"}},{s});')
    js.append(f'tl.fromTo("#{w}",{{scale:1}},{{scale:1.05,duration:{d},ease:"none"}},{s});')
    return w

# v3 (26 Dec, Shady: «بداية سخيفة… مختصرة والطف»; drop the pointing men; add Lama and Dal)
# VO take v3_2 at +0.2 s, no tempo change. PRODA wordmark stays on top, the suffix swaps per company.
TOTAL_ = 17.5
# ---------- open: Dal jumps out of the PRODA letters ("برودا.")
video('dal_out', 0, 1.05, 0.0, push=(1.0, 1.06), z=1)
wipe(1.05)

def company(en, ar, desc, s, e, cap_s):
    i = nid('sx')
    block(f'<div class="sfx" id="{i}"><div class="sen">{en}</div><div class="sar">{ar}</div></div>', s, e - s, 38)
    js.append(f'tl.fromTo("#{i}",{{opacity:0,x:220}},{{opacity:1,x:0,duration:0.35,ease:"expo.out"}},{s+0.02});')
    js.append(f'tl.to("#{i}",{{opacity:0,x:-160,duration:0.14,ease:"power2.in"}},{e-0.14});')
    caption(desc, cap_s, e - 0.04 - cap_s)

# persistent wordmark over all four companies
block('<div class="topgrad"></div>', 1.05, 11.95 - 1.05, 34)
block(f'<div id="wm">{LOGO}</div>', 1.05, 11.95 - 1.05, 37)
js.append('tl.fromTo("#wm",{opacity:0,scale:1.5,y:300},{opacity:1,scale:1,y:0,duration:0.45,ease:"expo.out"},1.07);')

# Events 1.05-3.85
video('booth', 1.05, 1.4, 0.2, push=(1.30, 1.40), origin='50% 0%')
video('beams', 2.45, 1.4, 0.0, push=(1.0, 1.1))
block('<div class="shade2"></div>', 2.45, 1.4, 3)
card('runway-1', 2.45, 0.7, 6, 560, 520, -6)
card('factory-4', 3.15, 0.7, 7, 560, 520, 6)
block('<div class="botgrad"></div>', 1.05, 10.9, 30)
company('EVENTS', 'برودا إيفنتس', 'للمعارض والفعاليات', 1.05, 3.85, 2.1)
wipe(3.85)
# Weddings 3.85-6.2
video('kosha', 3.85, 1.25, 0.0, push=(1.0, 1.12))
h1 = image('m-hall-empty', 5.1, 1.1, 'full', 1, 'transform-origin:50% 60%')
js.append(f'tl.fromTo("#{h1}",{{scale:1.0}},{{scale:1.08,duration:1.1,ease:"none"}},5.1);')
h3 = image('m-final', 5.4, 0.8, 'full', 2, 'transform-origin:50% 40%')
js.append(f'tl.fromTo("#{h3}",{{clipPath:"inset(0% 0% 0% 100%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"power3.inOut"}},5.4);')
js.append(f'tl.fromTo("#{h3}",{{scale:1.12}},{{scale:1.0,duration:0.8,ease:"power2.out"}},5.4);')
block('<div class="edge" id="edge1"></div>', 5.4, 0.36, 4)
js.append('tl.fromTo("#edge1",{x:1080},{x:0,duration:0.35,ease:"power3.inOut"},5.4);')
company('WEDDINGS', 'برودا للأفراح', 'لليلة العمر', 3.85, 6.2, 5.06)
wipe(6.2)
# Art 6.2-9.05
video('sculpt', 6.2, 1.45, 0.2, push=(1.0, 1.1))
video('cnc', 7.65, 1.4, 0.3, push=(1.15, 1.0))
company('ART', 'برودا آرت', 'للمجسمات والمنحوتات', 6.2, 9.05, 7.14)
wipe(9.05)
# Architects 9.05-11.95
video('archhook', 9.05, 2.9, 0.4, rate=1.2, push=(1.0, 1.08))
company('ARCHITECTS', 'برودا آركيتكتس', 'للتشطيبات والديكور', 9.05, 11.95, 10.26)
wipe(11.95)
# Lama: "وكلها برودا" (closed smile + gesture, she does not speak here)
video('lama_end', 11.95, 1.4, 0.0, push=(1.0, 1.06))
block('<div class="botgrad"></div>', 11.95, 1.4, 30)
caption('وكلها برودا', 12.02, 1.3)
# Dal takes his place as the D of PRODA: "من الفكرة للتجربة"
video('dal_in', 13.35, 2.2, 0.0, push=(1.0, 1.04))
# end card 15.55-17.5
S8 = 15.55
block(f'<div id="elogo">{LOGO}</div><div id="erule"></div>'
      '<div class="layer ar" id="esl">من الفكرة للتجربة</div>'
      '<div class="layer en" id="esub">Events · Weddings · Art · Architects</div>'
      '<div class="layer en" id="eurl">proda-sa.com · 0594440909</div>', S8, TOTAL_ - S8, 30, style='background:var(--ground)')
js += [f'tl.fromTo("#elogo",{{opacity:0}},{{opacity:1,duration:0.3}},{S8});',
       f'tl.fromTo("#erule",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power3.inOut"}},{S8+0.15});',
       f'tl.fromTo("#esl",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.4,ease:"expo.out"}},{S8+0.1});',
       f'tl.fromTo("#esub",{{opacity:0}},{{opacity:1,duration:0.4}},{S8+0.35});',
       f'tl.fromTo("#eurl",{{opacity:0}},{{opacity:1,duration:0.4}},{S8+0.55});']
TOTAL = TOTAL_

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
.topgrad { position:absolute; left:0; top:0; width:1080px; height:780px; background:linear-gradient(180deg,rgba(0,0,0,.85) 0%,rgba(0,0,0,.55) 55%,rgba(0,0,0,0)); }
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
#wm { position:absolute; left:300px; top:300px; width:480px; height:97px; }
#wm svg { width:100%; height:100%; }
.sfx { position:absolute; left:0; right:0; top:420px; text-align:center; }
.sen { font-family:Inter; font-weight:700; font-size:46px; letter-spacing:.5em; padding-left:.5em; color:var(--gold); }
.sar { font-family:"Plex Arabic"; font-weight:500; font-size:54px; direction:rtl; margin-top:4px; text-shadow:0 4px 24px rgba(0,0,0,.7); }
.edge { position:absolute; left:0; top:0; width:10px; height:1920px; background:var(--gold); box-shadow:0 0 40px rgba(201,171,110,.9); }
#wipe { position:absolute; left:0; top:0; width:1080px; height:1920px; background:var(--gold); z-index:33; }
.layer { position:absolute; left:0; right:0; text-align:center; }
.en { font-family:Inter; font-weight:500; letter-spacing:.32em; text-transform:uppercase; }
.ar { font-family:"Plex Arabic"; font-weight:500; direction:rtl; }
#elogo { position:absolute; left:160px; top:720px; width:760px; height:154px; }
#erule { position:absolute; left:390px; top:900px; width:300px; height:2px; background:var(--gold); }
#esl { top:950px; font-size:60px; }
#eslen { top:1030px; font-size:28px; color:var(--ink); }
#esub { top:1070px; font-size:26px; color:var(--gold); }
#eurl { top:1150px; font-size:26px; color:var(--mute); letter-spacing:.2em; }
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
