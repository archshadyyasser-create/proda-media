"""PRODA mall approval file (template), A4, Arabic with English under each label.
Writes approval_file.html; render.js turns it into PRODA-Mall-Approval-File-Template.pdf.
Blank fields are filled per job. Flat colours only (no transparency)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

FONTS = "".join(
    f"@font-face{{font-family:{fam};font-weight:{w};src:url(alexandria-{sub}-{w}-normal.woff2)}}"
    for fam, sub in (("Alx", "arabic"), ("AlxL", "latin")) for w in (400, 500, 600, 700))

CSS = FONTS + """
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#ffffff}
body{font-family:Alx,AlxL,sans-serif;color:#1b1916;font-size:10.5px;line-height:1.6}
.ltr{direction:ltr;unicode-bidi:isolate;font-family:AlxL,Alx,sans-serif}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.page:last-child{page-break-after:auto}
.band{background:#0c0b0a;color:#F6F3ED;padding:7mm 14mm 6mm;display:flex;justify-content:space-between;align-items:center}
.band img{height:7mm;display:block}
.band .t{text-align:start}
.band .t b{display:block;font-size:13px;font-weight:600}
.band .t span{display:block;font-family:AlxL;font-size:9.5px;color:#C8A96F;direction:ltr;text-align:right;margin-top:.6mm}
.body{padding:8mm 14mm 0;flex:1}
h1{font-size:22px;line-height:1.4;font-weight:700}
.h1en{font-family:AlxL;direction:ltr;text-align:right;color:#6b645a;font-size:12px;margin-top:1mm}
.lead{font-size:11px;line-height:1.75;margin-top:4mm;color:#3a352f}
.leaden{font-family:AlxL;direction:ltr;text-align:left;font-size:9.5px;line-height:1.55;color:#6b645a;margin-top:1.5mm}
h2{display:flex;align-items:baseline;gap:3mm;font-size:13.5px;font-weight:600;margin-top:7mm;padding-bottom:1.6mm;border-bottom:1.4px solid #C8A96F}
h2 .k{font-family:AlxL;color:#8C6D3A;font-size:13px;font-weight:600}
h2 .en{font-family:AlxL;font-size:10px;font-weight:500;color:#6b645a;margin-inline-start:auto;direction:ltr}
table{width:100%;border-collapse:collapse;margin-top:3mm}
th,td{border:1px solid #d8d1c4;padding:1.8mm 2.4mm;text-align:start;vertical-align:top}
th{background:#f3efe7;font-weight:600;font-size:10px}
th small,td small{display:block;font-family:AlxL;font-weight:400;font-size:8.5px;color:#6b645a;direction:ltr;text-align:right;line-height:1.35}
td.f{height:9mm}
table.pd td.lab{width:19%}
table.pd td{height:12mm}
td.lab{width:38%;background:#faf8f4;font-weight:500}
.chk{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 6mm;margin-top:3mm}
.chk div{display:flex;gap:2.4mm;align-items:flex-start}
.chk i{flex-shrink:0;width:3.6mm;height:3.6mm;border:1.2px solid #8C6D3A;margin-top:.9mm}
.chk b{font-weight:500}
.chk small{display:block;font-family:AlxL;font-size:8.5px;color:#6b645a;direction:ltr;text-align:right;line-height:1.35}
.note{margin-top:3mm;background:#f3efe7;border-inline-start:3px solid #C8A96F;padding:2.4mm 3.4mm;font-size:10px;line-height:1.65}
.note small{display:block;font-family:AlxL;font-size:8.8px;color:#6b645a;direction:ltr;text-align:left;margin-top:.6mm;line-height:1.4}
.toc{display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm;margin-top:3mm}
.toc div{display:flex;gap:2.6mm;align-items:baseline;border-bottom:1px solid #e6e0d5;padding-bottom:1.4mm}
.toc .k{font-family:AlxL;color:#8C6D3A;font-weight:600;font-size:11px;width:6mm;flex-shrink:0}
.toc small{display:block;font-family:AlxL;font-size:8.5px;color:#6b645a;direction:ltr;text-align:right}
.sign{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:3mm}
.sign div{border:1px solid #d8d1c4;padding:2.4mm 3mm;height:27mm;display:flex;flex-direction:column}
.sign b{font-weight:600;font-size:10.5px}
.sign small{font-family:AlxL;font-size:8.5px;color:#6b645a;direction:ltr;text-align:right}
.sign span{margin-top:auto;font-size:9px;color:#6b645a;border-top:1px dotted #b9b0a1;padding-top:1.2mm}
ol.ms{margin-top:3mm;padding-inline-start:5mm}
ol.ms li{margin-bottom:1.6mm}
ol.ms li small{display:block;font-family:AlxL;font-size:8.8px;color:#6b645a;direction:ltr;text-align:left;line-height:1.4}
.foot{padding:3.5mm 14mm 5mm;border-top:1px solid #d8d1c4;margin:0 0 0;display:flex;justify-content:space-between;gap:6mm;font-size:8px;line-height:1.5;color:#6b645a}
.foot .own{flex:1}
.foot .own span{display:block;font-family:AlxL;direction:ltr;text-align:right}
.foot .pg{font-family:AlxL;white-space:nowrap;align-self:flex-end}
"""

def band(n):
    if n == 1:
        return '<div class="band"><div class="t"><b>برودا · PRODA</b><span>Design · Factory · Installation · Riyadh</span></div><img src="img/logo.svg" alt="PRODA"></div>'
    return ('<div class="band"><div class="t"><b>ملف موافقة إدارة المول</b><span>Mall approval file</span></div>'
            '<img src="img/logo.svg" alt="PRODA"></div>')

FOOT = ('<div class="foot"><div class="own">هذا الملف وما فيه من تصاميم ورسومات ملكٌ لبرودا، ولا يجوز نسخه أو استخدامه أو مشاركته مع أي طرف آخر دون موافقة كتابية من برودا.'
        '<span>© PRODA. This file and the designs and drawings in it are the property of PRODA. Do not copy, use or share them without PRODA\u2019s written consent.</span></div>'
        '<div class="pg"><span class="ltr">{n} / 4 · Ref: ________</span></div></div>')

def row(ar, en, cls='f'):
    return f'<tr><td class="lab">{ar}<small>{en}</small></td><td class="{cls}"></td></tr>'

def chk(items):
    return '<div class="chk">' + ''.join(f'<div><i></i><p><b>{a}</b><small>{e}</small></p></div>' for a, e in items) + '</div>'

def h2(k, ar, en):
    return f'<h2><span class="k">{k}</span>{ar}<span class="en">{en}</span></h2>'

P1 = f"""
<h1>ملف موافقة إدارة المول</h1>
<p class="h1en">Mall approval file</p>
<p class="lead">يجمع هذا الملف كل ما تطلبه إدارة المول قبل تصنيع القطعة وتركيبها: المخططات والارتفاعات، والخامات وشهادات مقاومة الحريق، والأحمال والأوزان، وجدول التركيب الليلي، وأسماء الفريق، والتأمين، وطريقة التنفيذ. تُجهّزه برودا وتسلّمه خلال ٤٨ ساعة من اعتماد التصميم.</p>
<p class="leaden">Everything the mall asks for before a piece is built and installed, in one file. PRODA prepares it and hands it over within 48 hours of design sign-off.</p>
{h2('00', 'بيانات المشروع', 'Project details')}
<table class="pd">
<tr><td class="lab">اسم المول والمدينة<small>Mall and city</small></td><td></td><td class="lab">صاحب الطلب<small>Requested by</small></td><td></td></tr>
<tr><td class="lab">موقع القطعة في المول<small>Position in the mall</small></td><td></td><td class="lab">القطعة أو الخدمة<small>Piece or service</small></td><td></td></tr>
<tr><td class="lab">ليلة التركيب<small>Installation night</small></td><td></td><td class="lab">ليلة الفك<small>Dismantling night</small></td><td></td></tr>
<tr><td class="lab">فترة العرض<small>Display period</small></td><td></td><td class="lab">مشرف برودا وجواله<small>PRODA supervisor, mobile</small></td><td></td></tr>
</table>
{h2('', 'محتويات الملف', 'Contents')}
<div class="toc">
<div><span class="k">01</span><p>المخططات والارتفاعات<small>Drawings and heights</small></p></div>
<div><span class="k">02</span><p>الخامات وشهادات الحريق<small>Materials and fire certificates</small></p></div>
<div><span class="k">03</span><p>الكهرباء والأوزان وحماية الأرضية<small>Power, weights, floor protection</small></p></div>
<div><span class="k">04</span><p>جدول التركيب والفك وأسماء الفريق<small>Build and dismantling schedule, crew</small></p></div>
<div><span class="k">05</span><p>طريقة التنفيذ والسلامة<small>Method statement and safety</small></p></div>
<div><span class="k">06</span><p>التأمين والصيانة خلال الموسم<small>Insurance and in-season maintenance</small></p></div>
</div>
{h2('', 'اعتماد إدارة المول', 'Mall sign-off')}
<div class="sign">
<div><b>التسويق</b><small>Marketing</small><span>الاسم والتوقيع والتاريخ</span></div>
<div><b>التشغيل</b><small>Operations</small><span>الاسم والتوقيع والتاريخ</span></div>
<div><b>الأمن والسلامة</b><small>Safety and security</small><span>الاسم والتوقيع والتاريخ</span></div>
</div>
<div class="note">لا يبدأ التصنيع قبل اعتماد إدارة المول كتابياً، وأي تعديل بعد الاعتماد يُعاد تقديمه للموافقة.<small>Fabrication starts only after the mall\u2019s written approval. Any change after approval is resubmitted.</small></div>
"""

MAT = [('الهيكل', 'Structure', 'حديد', 'Steel'),
       ('الكتلة والنحت', 'Body and carving', 'فوم', 'Foam'),
       ('الكسوة', 'Shell', 'فايبر جلاس', 'Fibreglass (GRP)'),
       ('الألواح', 'Panels', 'MDF أو خشب', 'MDF or timber'),
       ('الدهان والتشطيب', 'Paint and finish', '', ''),
       ('الإضاءة', 'Lighting', 'LED', 'LED'),
       ('الجرافيك والطباعة', 'Graphics and print', '', ''),
       ('', '', '', '')]

def mat_rows():
    out = []
    for a, e, m, me in MAT:
        out.append(f'<tr><td class="f">{a}<small>{e}</small></td><td>{m}<small>{me}</small></td><td></td><td></td><td></td></tr>')
    return ''.join(out)

P2 = f"""
{h2('01', 'المخططات والارتفاعات', 'Drawings and heights')}
{chk([('مخطط الموقع ومكان القطعة في المول', 'Site plan with the piece\u2019s position'),
      ('واجهات بالمقاسات وأقصى ارتفاع', 'Dimensioned elevations, maximum height'),
      ('مناظير ثلاثية الأبعاد', '3D views'),
      ('المسافة إلى الممرات ومخارج الطوارئ', 'Clearance to walkways and escape routes')])}
<table>
{row('أقصى ارتفاع (م)', 'Maximum height (m)')}
{row('المساحة على الأرض (م × م)', 'Footprint (m × m)')}
{row('أقرب مسافة إلى ممر أو مخرج طوارئ (م)', 'Nearest clearance to a walkway or exit (m)')}
{row('الحواف والزوايا تحت ١ م', 'Edges and corners below 1 m')}
</table>
{h2('02', 'الخامات وشهادات مقاومة الحريق', 'Materials and fire certificates')}
<table>
<tr><th>الجزء<small>Part</small></th><th>الخامة<small>Material</small></th><th>درجة مقاومة الحريق والمواصفة<small>Fire class and standard</small></th><th>الشهادة (المورّد ورقمها)<small>Certificate (supplier, no.)</small></th><th>مرفقة<small>Attached</small></th></tr>
{mat_rows()}
</table>
<div class="note">تُرفق شهادة المورّد لكل خامة كما هي، بدرجتها ورقمها، ولا يُكتفى بوصف الخامة بأنها مقاومة للحريق.<small>Each material carries its supplier\u2019s certificate with the class and number, not a description alone.</small></div>
"""

P3 = f"""
{h2('03', 'الكهرباء والأوزان وحماية الأرضية', 'Power, weights and floor protection')}
<table>
{row('الحمل الكهربائي الكلي (كيلوواط)', 'Total electrical load (kW)')}
{row('نقطة التوصيل المطلوبة من المول', 'Connection point needed from the mall')}
{row('ساعات التشغيل اليومية', 'Daily operating hours')}
{row('وزن كل قطعة (كجم)', 'Weight of each piece (kg)')}
{row('طريقة حماية الأرضية تحت القواعد', 'Floor protection under every base')}
</table>
{chk([('بلا تثبيت أو حفر في أرضية المول', 'No fixing or drilling into the mall floor'),
      ('بلا كيابل مكشوفة أو عابرة للممر', 'No exposed cables, none across a walkway'),
      ('الإضاءة والكهرباء مجرّبة في المصنع', 'Lighting and power tested in the factory'),
      ('القطعة مجمّعة تجريبياً في المصنع قبل النقل', 'Piece dry-assembled in the factory before transport')])}
{h2('04', 'جدول التركيب والفك وأسماء الفريق', 'Build and dismantling schedule, crew')}
<table>
<tr><th style="width:44%">البند<small>Item</small></th><th style="width:28%">التركيب<small>Build</small></th><th>الفك<small>Dismantling</small></th></tr>
<tr><td>التاريخ<small>Date</small></td><td class="f"></td><td></td></tr>
<tr><td>النافذة الزمنية (بعد إغلاق المول)<small>Time window (after closing)</small></td><td class="f"></td><td></td></tr>
<tr><td>مدخل التحميل والمصعد<small>Loading bay and lift</small></td><td class="f"></td><td></td></tr>
<tr><td>المركبة ورقم اللوحة<small>Vehicle and plate</small></td><td class="f"></td><td></td></tr>
</table>
<table>
<tr><th style="width:8%">#</th><th>الاسم<small>Name</small></th><th>رقم الهوية أو الإقامة<small>ID or iqama no.</small></th><th>الدور<small>Role</small></th></tr>
""" + ''.join(f'<tr><td class="ltr">{i}</td><td class="f"></td><td></td><td></td></tr>' for i in range(1, 6)) + "</table>"

P4 = f"""
{h2('05', 'طريقة التنفيذ والسلامة', 'Method statement and safety')}
<ol class="ms">
<li>الوصول إلى مدخل التحميل في الموعد المعتمد، وتسليم أسماء الفريق لأمن المول.<small>Arrive at the loading bay at the approved time; crew list handed to mall security.</small></li>
<li>حماية الأرضية ومسار النقل قبل إدخال أي قطعة.<small>Protect the floor and the route before any piece comes in.</small></li>
<li>عزل منطقة العمل بحواجز ولوحات تنبيه طوال التركيب.<small>Barriers and warning signs around the work area throughout.</small></li>
<li>تجميع القطع المجهّزة في المصنع، ثم توصيل الإضاءة من النقطة المعتمدة.<small>Assemble the factory-prepared parts, then connect lighting at the approved point.</small></li>
<li>اختبار الإضاءة والثبات، وتصوير القطعة بعد التركيب.<small>Test lighting and stability; photograph the piece after installation.</small></li>
<li>تنظيف الموقع وإخراج المخلفات قبل فتح المول، وتسليم الموقع لمسؤول التشغيل.<small>Clean up and remove all waste before opening; hand over to mall operations.</small></li>
</ol>
{chk([('معدات السلامة الشخصية لكل الفريق', 'PPE for every crew member'),
      ('طفاية حريق في منطقة العمل', 'Fire extinguisher at the work area'),
      ('مشرف من برودا طوال التركيب والفك', 'A PRODA supervisor throughout build and dismantling'),
      ('سلالم ومعدات رفع مفحوصة', 'Checked ladders and lifting gear')])}
{h2('06', 'التأمين والصيانة خلال الموسم', 'Insurance and in-season maintenance')}
<table>
{row('وثيقة تأمين المسؤولية تجاه الغير (الشركة ورقم الوثيقة)', 'Public liability policy (insurer, policy no.)')}
{row('مدة سريان الوثيقة', 'Policy validity')}
{row('زيارات الصيانة خلال فترة العرض', 'Maintenance visits during the display period')}
{row('رقم الطوارئ لفريق برودا', 'PRODA emergency number')}
</table>
<div class="note">بعد انتهاء فترة العرض تُفك القطعة في ليلة واحدة، ويُسلَّم الموقع نظيفاً لإدارة المول.<small>After the display period the piece comes down in one night and the space is handed back clean.</small></div>
"""

pages = [P1, P2, P3, P4]
html = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>PRODA mall approval file</title><style>' + CSS + '</style></head><body>'
        + ''.join(f'<section class="page">{band(i)}<div class="body">{p}</div>{FOOT.format(n=i)}</section>' for i, p in enumerate(pages, 1))
        + '</body></html>')
open(os.path.join(HERE, 'approval_file.html'), 'w', encoding='utf-8').write(html)
print('ok')
