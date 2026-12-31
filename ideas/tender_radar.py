"""Government tender radar for the daily ideas run.
Input: one or more files holding the page text of https://mnaqasat.daall.sa/today/YYYY-MM-DD
(fetched with Apify web-fetch, formats=["text"]; either the raw text or the Apify JSON result).
Output: tenders whose name or activity fits PRODA's work, sorted by deadline.
Send the list to Shady only; never commit tender lists to this public repo.
"""
import json, re, sys
KW = re.compile(r'معرض|معارض|جناح|أجنحة|فعالي|احتفا|التأسيس|رمضان|الأعياد|عيد الفطر|عيد الأضحى|ديكور|زين|تزيين|مجسم|مناسب|حفل|خيم|اليوم الوطني|يوم العلم|منصة احتفال|مسرح|أثاث')
NOISE = re.compile(r'تقنية المعلومات|برمج|رخص|الأمن السيبراني|قطع غيار|مطابخ|الادوية')
REC = re.compile(r'(متبقي (\d+) يوم|انتهى التقديم)(.*?)نُشر (\S{10})الرقم المرجعي(\d+)آخر موعد(\S{10})(?:.*?النشاط(.*?)نوع المنافسة(.*?)مدة العقد(.*?)قيمة الوثائق([\d,]+) ر\.س)?')

def text_of(path):
    raw = open(path, encoding='utf-8').read()
    try:
        j = json.loads(raw)
        body = j.get('body', raw)
        return json.loads(body).get('text', body) if isinstance(body, str) and body.startswith('{') else body
    except Exception:
        return raw

hits = {}
for p in sys.argv[1:]:
    t = text_of(p)
    for r in re.split(r'(?=متبقي \d+ يوم|انتهى التقديم)', t):
        m = REC.match(r)
        if not m:
            continue
        name, act = m.group(3).strip(), (m.group(7) or '').strip()
        if (KW.search(name) or 'المعارض' in act or ('إطارية' in name and 'المعارض' in act)) and not NOISE.search(name + act):
            hits[m.group(5)] = dict(status=('AWARDED ' if 'مُرسّاة' in name else '') + m.group(1), name=name.replace('مُرسّاة', ''), published=m.group(4), due=m.group(6), activity=act, doc_fee=m.group(10),
                                    link='https://mnaqasat.daall.sa/tender/' + m.group(5))
for ref, h in sorted(hits.items(), key=lambda x: x[1]['due']):
    print(h['due'], '|', h['status'], '|', h['name'][:160], '|', h['activity'][:40], '| docs SAR', h['doc_fee'], '|', h['link'])
