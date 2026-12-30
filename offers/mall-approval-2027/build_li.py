"""LinkedIn document (6 pages, 1080x1350): what a mall asks for before Ramadan decor goes up.
Writes li/li_N.html; render with render_li.js. Flat colours, no photos."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'li'); os.makedirs(OUT, exist_ok=True)

FONTS = "".join(
    f"@font-face{{font-family:{fam};font-weight:{w};src:url(../alexandria-{sub}-{w}-normal.woff2)}}"
    for fam, sub in (("Alx", "arabic"), ("AlxL", "latin")) for w in (400, 500, 600, 700))

CSS = FONTS + """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;background:#0c0b0a;overflow:hidden}
body{font-family:Alx,AlxL,sans-serif;color:#F6F3ED}
.ltr{direction:ltr;unicode-bidi:isolate;font-family:AlxL,Alx}
.p{position:relative;width:1080px;height:1350px;padding:70px 76px 64px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;direction:ltr}
.top img{height:34px;display:block}
.top .n{font-family:AlxL;font-size:22px;color:#C8A96F;font-weight:500;letter-spacing:.06em}
.kick{color:#C8A96F;font-size:28px;font-weight:600;margin-top:58px}
h1{font-size:62px;line-height:1.4;font-weight:700;margin-top:30px}
.en{font-family:AlxL;direction:ltr;text-align:left;color:#c9c3b7;font-size:26px;line-height:1.45;font-weight:400;margin-top:18px}
.body{font-size:31px;line-height:1.75;margin-top:28px}
.swipe{font-size:24px;color:#C8A96F;margin-top:26px}
/* cover: a stack of file tabs */
.stack{margin-top:auto;position:relative;height:560px}
.stack .s{position:absolute;inset-inline-start:0;width:928px;height:86px;border-radius:14px;display:flex;align-items:center;gap:26px;padding:0 36px;font-size:32px;font-weight:600}
.stack .s .k{font-family:AlxL;font-size:30px;width:54px}
.stack .s small{margin-inline-start:auto;font-family:AlxL;font-size:21px;font-weight:400;direction:ltr}
.s1{top:0;background:#1a1815;border:2px solid #35312b;color:#c9c3b7}
.s2{top:94px;background:#211e1a;border:2px solid #3d3830;color:#d7d1c6}
.s3{top:188px;background:#29251f;border:2px solid #453f35;color:#e4ded3}
.s4{top:282px;background:#322d26;border:2px solid #4e473c;color:#F6F3ED}
.s5{top:376px;background:#3b352c;border:2px solid #585044;color:#F6F3ED}
.s6{top:470px;background:#C8A96F;border:2px solid #C8A96F;color:#0c0b0a}
.s6 .k,.s6 small{color:#0c0b0a}
.s1 .k,.s2 .k,.s3 .k,.s4 .k,.s5 .k{color:#C8A96F}
/* timeline */
.tl{margin-top:auto;margin-bottom:24px;display:flex;flex-direction:column;gap:0}
.tl div{display:grid;grid-template-columns:200px 44px 1fr;align-items:center;min-height:104px}
.tl .d{font-size:30px;font-weight:600;color:#C8A96F}
.tl .dot{width:22px;height:22px;border-radius:50%;background:#C8A96F;justify-self:center;position:relative}
.tl b{font-size:33px;font-weight:600}
.tl span{display:block;font-size:26px;color:#c9c3b7;font-weight:400;margin-top:4px}
.tl .line{grid-column:2;width:3px;height:100%;background:#4e473c;justify-self:center}
.grid6{margin-top:auto;margin-bottom:auto;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.grid6 div{background:#1a1815;border:2px solid #35312b;border-radius:16px;padding:32px 32px;min-height:236px}
.grid6 .k{font-family:AlxL;color:#C8A96F;font-size:26px;font-weight:600}
.grid6 b{display:block;font-size:36px;font-weight:600;margin-top:12px;line-height:1.35}
.grid6 span{display:block;font-size:26px;line-height:1.55;color:#c9c3b7;margin-top:10px}
.steps{margin-top:auto;margin-bottom:auto;display:flex;flex-direction:column;gap:30px}
.steps div{display:flex;gap:26px;border-top:2px solid #C8A96F;padding-top:28px}
.steps .k{font-family:AlxL;color:#C8A96F;font-size:42px;font-weight:600;line-height:1.1;width:76px;flex-shrink:0}
.steps b{display:block;font-size:38px;font-weight:600}
.steps span{display:block;font-size:28px;line-height:1.6;color:#c9c3b7;margin-top:8px}
.cta{margin-top:auto;background:#F6F3ED;color:#0c0b0a;border-radius:18px;padding:46px 48px}
.cta .a{font-size:40px;font-weight:700;line-height:1.45}
.cta .b{font-size:30px;line-height:1.6;margin-top:16px}
.cta .c{font-family:AlxL;direction:ltr;text-align:right;font-size:30px;font-weight:600;margin-top:24px}
.own{margin-top:26px;font-size:19px;line-height:1.55;color:#8d867b}
.end{margin-top:22px;display:flex;justify-content:center}
.end img{height:44px}
"""

TOP = '<div class="top"><img src="../img/logo.svg" alt="PRODA"><div class="n">{n} / 6</div></div>'

PAGES = [
 # 1 cover
 """<div class="kick">قبل رمضان</div>
<h1>قبل تركيب ديكور رمضان<br>في المول، ماذا تطلب الإدارة؟</h1>
<p class="en">What a mall asks for before your Ramadan decor goes up.</p>
<div class="stack">
<div class="s s1"><span class="k">01</span>المخططات والارتفاعات<small>Drawings</small></div>
<div class="s s2"><span class="k">02</span>الخامات وشهادات الحريق<small>Fire certificates</small></div>
<div class="s s3"><span class="k">03</span>الكهرباء والأوزان<small>Power and weights</small></div>
<div class="s s4"><span class="k">04</span>جدول التركيب الليلي<small>Night build</small></div>
<div class="s s5"><span class="k">05</span>أسماء الفريق<small>Crew list</small></div>
<div class="s s6"><span class="k">06</span>التأمين وطريقة التنفيذ<small>Insurance, method</small></div>
</div>
<p class="swipe">تصفّح ←</p>""",
 # 2 approval before fabrication
 """<div class="kick">الموافقة قبل التصنيع</div>
<h1>لا تدخل قطعة إلى المول<br>قبل اعتماد ملفها</h1>
<p class="body">يعتمد التسويق الفكرة، والتشغيل الكهرباء والتحميل، والسلامة الخامات والارتفاعات. وكل ورقة ناقصة تعيد الملف إلى أوّله.</p>
<p class="en">Marketing, operations and safety each sign off. One missing paper sends the file back.</p>
<div class="tl">
<div><span class="d">اليوم</span><span class="dot"></span><p><b>الفكرة والتصميم</b><span>Idea and design</span></p></div>
<div><span class="d">٢٠ يناير</span><span class="dot"></span><p><b>آخر موعد للحجز</b><span>Last booking day</span></p></div>
<div><span class="d">بعدها</span><span class="dot"></span><p><b>ملف المول واعتماده، ثم التصنيع</b><span>Mall file, approval, fabrication</span></p></div>
<div><span class="d">٨ فبراير</span><span class="dot"></span><p><b>أول يوم في رمضان تقريباً</b><span>Ramadan expected to begin</span></p></div>
</div>""",
 # 3 six things
 """<div class="kick">ملف الموافقة</div>
<h1>ستة أشياء تطلبها<br>إدارة المول عادةً</h1>
<div class="grid6">
<div><span class="k">01</span><b>المخططات والارتفاعات</b><span>مكان القطعة، والواجهات، وأقصى ارتفاع.</span></div>
<div><span class="k">02</span><b>الخامات وشهادات الحريق</b><span>شهادة المورّد لكل خامة، بدرجتها ورقمها.</span></div>
<div><span class="k">03</span><b>الكهرباء والأوزان</b><span>الحمل الكهربائي، ونقطة التوصيل، ووزن كل قطعة.</span></div>
<div><span class="k">04</span><b>جدول التركيب الليلي</b><span>الليلة، والساعات، ومدخل التحميل والمصعد.</span></div>
<div><span class="k">05</span><b>أسماء الفريق</b><span>الاسم والهوية لكل شخص يدخل المول.</span></div>
<div><span class="k">06</span><b>التأمين وطريقة التنفيذ</b><span>وثيقة المسؤولية تجاه الغير، وخطوات العمل.</span></div>
</div>""",
 # 4 night install
 """<div class="kick">ليلة التركيب</div>
<h1>بعد إغلاق المول،<br>وقبل أن يفتح</h1>
<p class="en">After the mall closes, before it opens.</p>
<div class="steps">
<div><span class="k">01</span><p><b>تجميع تجريبي في المصنع</b><span>تُجمَّع القطعة وتُجرَّب إضاءتها في مصنعنا قبل النقل.</span></p></div>
<div><span class="k">02</span><p><b>حماية الأرضية، بلا حفر</b><span>قواعد محمية، ولا تثبيت في أرضية المول.</span></p></div>
<div><span class="k">03</span><p><b>منطقة عمل معزولة</b><span>حواجز ولوحات تنبيه، ومشرف من برودا طوال الليل.</span></p></div>
<div><span class="k">04</span><p><b>تسليم نظيف</b><span>تنظيف الموقع وتسليمه للتشغيل قبل فتح الأبواب.</span></p></div>
</div>""",
 # 5 what we need
 """<div class="kick">ما نحتاجه منكم</div>
<h1>ثلاثة أشياء فقط</h1>
<p class="en">Three things from you. We prepare the rest.</p>
<div class="steps">
<div><span class="k">01</span><p><b>اسم المول وموقع القطعة</b><span>البهو أو الممر أو المدخل، مع صورة للمكان.</span></p></div>
<div><span class="k">02</span><p><b>دليل التجهيز من إدارة المول</b><span>أو اسم المسؤول فيها، لنعرف شروطها من البداية.</span></p></div>
<div><span class="k">03</span><p><b>التواريخ</b><span>ليلة التركيب، وفترة العرض، وموعد الفك.</span></p></div>
</div>""",
 # 6 CTA
 """<div class="kick">من مصنعنا في الرياض</div>
<h1>نجهّز ملف موافقة المول<br>خلال ٤٨ ساعة</h1>
<p class="en">We prepare the mall approval file within 48 hours of design sign-off.</p>
<div class="cta"><p class="a">من اعتماد التصميم، يصلكم الملف كاملاً لتقديمه لإدارة المول.</p>
<p class="b">آخر موعد لحجز ديكورات رمضان ٢٠ يناير.</p>
<p class="c">0594440909 · proda-sa.com</p></div>
<p class="own">جميع الحقوق محفوظة لبرودا، ولا يجوز نسخ هذا المحتوى أو استخدامه دون إذن كتابي. © PRODA</p>
<div class="end"><img src="../img/logo.svg" alt="PRODA"></div>""",
]

for i, body in enumerate(PAGES, 1):
    html = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="p">{TOP.format(n=i)}{body}</div></body></html>'
    open(os.path.join(OUT, f'li_{i}.html'), 'w', encoding='utf-8').write(html)
print('ok', len(PAGES))
