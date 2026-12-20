import json,re
A=json.load(open('added2.json'))
NEW={
 'blvdcity':('big','season',{'en':("Boulevard Riyadh City","Outdoor activation pieces · Riyadh · 2022"),'ar':("بوليفارد رياض سيتي","عناصر وتفعيلات خارجية · الرياض · 2022")}),
 'blvdworld':('big','season',{'en':("Boulevard World letters","Entrance letters · Riyadh · 2022"),'ar':("حروف بوليفارد وورلد","حروف المدخل · الرياض · 2022")}),
 'tawal':('exh','exh',{'en':("TAWAL","Office brand activation · 2022"),'ar':("توال","تفعيل علامة داخل المكتب · 2022")}),
 'tahakom':('exh','exh',{'en':("Tahakom","Eid Al-Adha office decor · 2022"),'ar':("تحكم","ديكور عيد الأضحى في المكتب · 2022")}),
}
SVG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 7h13v12H3zM8 7V4h13v12h-5"/></svg>'
def badge(lang,n): return f'View all {n} photos' if lang=='en' else f'شوف كل الصور ({n})'
def run(src,dst,lang,base):
    s=open(src,encoding='utf8').read()
    i=s.find('window.PRODA=')+len('window.PRODA='); j=s.find('</script>',i)
    P=json.loads(s[i:j]); D=P['data']
    for slug,(grp,dc,names) in NEW.items():
        assert slug not in D; n,m=names[lang]; D[slug]={'n':n,'m':m,'p':A[slug]['add']}
    s=s[:i]+json.dumps(P,ensure_ascii=False)+s[j:]
    for slug,(grp,dc,names) in NEW.items():
        n,m=names[lang]; w,h=A[slug]['t']
        card=(f'<button type="button" class="pc" data-s="{slug}" data-c="{dc}"><span class="zoom"><img src="{base}{slug}-t.webp" width="{w}" height="{h}" alt="{n}" loading="lazy" decoding="async">'
              f'<span class="bds"><span class="bd">{SVG}{badge(lang,len(D[slug]["p"]))}</span></span></span><b>{n}</b><span class="m">{m}</span></button>')
        g=re.search(r'<section class="pg" data-g="'+grp+r'">.*?</div><button type="button" class="btn o more">',s,re.S)
        k=g.end()-len('</div><button type="button" class="btn o more">'); s=s[:k]+card+s[k:]
    for grp in ('big','exh'):
        g=re.search(r'<section class="pg" data-g="'+grp+r'">.*?</section>',s,re.S); cnt=len(re.findall(r'class="pc" data-s=',g.group(0)))
        seg=re.sub(r'(class="btn o more">[^<(]*\()\d+(\))',lambda m:m.group(1)+str(cnt)+m.group(2),g.group(0)); s=s[:g.start()]+seg+s[g.end():]; print(lang,grp,cnt)
    tot=len(re.findall(r'<button type="button" class="pc" data-s=',s)); print(lang,'total',tot)
    s,c=re.subn(r'(<h2>(?:Our work|أعمالنا)</h2><p>)44 ',lambda m:m.group(1)+f'{tot} ',s); assert c==1
    open(dst,'w',encoding='utf8').write(s)
run('base_en.html','index.html','en','assets/p/'); run('base_ar.html','ar/index.html','ar','../assets/p/')
