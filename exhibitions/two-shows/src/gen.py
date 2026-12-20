HEAD='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:A;src:url(alexandria-arabic-400-normal.woff2);font-weight:400}
@font-face{font-family:A;src:url(alexandria-arabic-600-normal.woff2);font-weight:600}
@font-face{font-family:A;src:url(alexandria-arabic-700-normal.woff2);font-weight:700}
@font-face{font-family:A;src:url(alexandria-latin-600-normal.woff2);font-weight:600;unicode-range:U+0000-00FF}
@font-face{font-family:A;src:url(alexandria-latin-700-normal.woff2);font-weight:700;unicode-range:U+0000-00FF}
@font-face{font-family:M;src:url(mont.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 45%,#2d2219 0%,#17120c 70%,#0f0c08 100%);color:#fff;font-family:A,sans-serif;text-align:center}
.pill{display:inline-block;background:#e3c27e;color:#1a140d;font-family:M;font-weight:700;font-size:30px;border-radius:40px;padding:14px 30px;direction:ltr}
.t{position:absolute;left:60px;right:60px;top:80px}
h1{font-weight:700;font-size:76px;line-height:1.25;margin-top:34px}
.en{font-family:M;font-weight:600;font-size:24px;letter-spacing:4px;color:#d9b66e;margin-top:30px;direction:ltr}
.booth{position:absolute;left:0;top:380px;width:1080px;height:660px;display:block;object-fit:cover;-webkit-mask-image:radial-gradient(ellipse 60% 62% at 50% 50%,#000 70%,transparent 100%)}
.route{position:absolute;left:80px;right:80px;top:1060px;display:flex;justify-content:space-between;align-items:center;direction:rtl}
.route div b{display:block;font-weight:700;font-size:36px}
.route div span{display:block;font-weight:600;font-size:30px;color:#d9b66e;margin-top:6px}
.arrow{font-family:M;font-size:56px;color:#d9b66e}
.foot{position:absolute;left:0;right:0;bottom:44px}
.foot img{height:34px;display:block;margin:0 auto}
.foot p{font-size:19px;color:#bfb3a0;margin-top:14px}
.panel{background:#33281b;border-radius:28px;padding:30px 40px;display:flex;align-items:center;gap:30px;margin-top:26px;text-align:right}
.num{flex:none;width:74px;height:74px;border-radius:50%;background:#e3c27e;color:#1a140d;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.panel b{display:block;font-weight:700;font-size:38px;line-height:1.35}
.panel span{display:block;font-family:M;font-weight:500;font-size:23px;color:#d9b66e;margin-top:8px;direction:ltr;text-align:right}
.row{display:flex;justify-content:space-between;align-items:center;gap:20px}
.row .v{font-weight:600;font-size:40px;color:#d9b66e;white-space:nowrap}
.big{font-weight:700;font-size:44px;line-height:1.5;margin-top:30px}
.wa{display:inline-block;background:#e3c27e;color:#1a140d;font-weight:700;font-size:44px;border-radius:50px;padding:18px 44px;margin-top:50px}
</style></head><body><div class="s">'''
TAIL='</div></body></html>'
IND='برودا جهة تصنيع مستقلة، وليست الجهة المنظمة للمعرضين'
def foot(ind=True): return f'<div class="foot"><img src="logo.svg">'+(f'<p>{IND}</p>' if ind else '')+'</div>'
S={}
S['1']=HEAD+'''<div class="t"><div class="pill">Jeddah Construct + Big 5 Construct Saudi 2027</div><h1>جناح واحد لمعرضين</h1><div class="en">ONE STAND, TWO SHOWS</div></div>
<img class="booth" src="booth.jpg">
<div class="route"><div><b>جدة</b><span>٢٢ إلى ٢٤ مارس</span></div><div class="arrow">&larr;</div><div><b>الرياض</b><span>٢٤ إلى ٢٧ مايو</span></div></div>'''+foot()+TAIL
steps=[('نصمّم الجناح ونصنعه لمعرض جدة','Designed and built for Jeddah'),
       ('بعد المعرض نفكّه وننقله إلى مصنعنا','Taken down and brought back to our factory'),
       ('نخزّنه ونجدّد الجرافيك، ونعدّله إن اختلفت المساحة','Stored, graphics refreshed, resized if needed'),
       ('نعيد تركيبه في معرض الرياض','Installed again in Riyadh')]
P=''.join(f'<div class="panel"><div class="num">{"١٢٣٤"[i]}</div><div><b>{a}</b><span>{e}</span></div></div>' for i,(a,e) in enumerate(steps))
S['2']=HEAD+f'<div class="t"><h1 style="margin-top:0">كيف يعمل؟</h1><div class="en">HOW IT WORKS</div><div style="margin-top:44px">{P}</div></div>'+foot()+TAIL
rows=[('اعتماد التصميم','٨ فبراير','Design approved'),('Jeddah Construct، جدة','٢٢ إلى ٢٤ مارس','Show 1'),('Big 5 Construct Saudi، الرياض','٢٤ إلى ٢٧ مايو','Show 2')]
R=''.join(f'<div class="panel"><div class="row" style="flex:1"><div><b>{a}</b><span>{e}</span></div><div class="v">{v}</div></div></div>' for a,v,e in rows)
S['3']=HEAD+f'<div class="t"><h1 style="margin-top:0">المواعيد</h1><div class="en">THE DATES</div><div style="margin-top:44px">{R}</div><div class="big">شهران بين المعرضين،<br>وجناح واحد يكفي لهما</div></div>'+foot()+TAIL
S['4']=HEAD+'''<div class="t" style="top:300px"><h1 style="margin-top:0">مشارك في المعرضين؟</h1><div class="en">EXHIBITING AT BOTH?</div><div class="big" style="font-weight:600;font-size:38px;color:#ece4d6">أرسلوا لنا مساحة الجناح في كل معرض،<br>ونرد عليكم بالتصميم والعرض</div><div class="wa">واتساب 0594440909</div></div>'''+foot()+TAIL
for k,v in S.items(): open(f's{k}.html','w').write(v)
