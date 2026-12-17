import sys,os; sys.argv=['x','/home/claude/w/out/bf']; exec(open('/home/claude/w/ex.py').read().split("for i,d in enumerate(S,1): show(i,d)")[0]); exec(open('/home/claude/w/story.py').read().split("D='")[0].split("from ds import *")[1])
O2='/home/claude/proda-media/exhibitions/stories/'; os.makedirs(O2,exist_ok=True)
def clean(k):
    im=Image.open(f'{SRC}/{k}.png').convert('RGB').resize((1080,1350))
    if k=='city':
        t=im.crop((0,0,1080,400)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(30)); m=Image.new('L',(1080,400),255); [m.paste(int(255*(1-(y-310)/60)) if y<370 else 0,(0,y,1080,y+1)) for y in range(310,400)]; im.paste(t,(0,0),m)
    q='/tmp/%s.png'%k; im.save(q); return ext(q)
for k,pill,h,he,l1,l2 in [(d[0],d[1],d[3],d[4],d[2],d[5]) for d in S]+[('build','لشركات تنظيم المعارض والفعاليات','المشروع عندك، والمصنع عندنا','YOU HOLD THE PROJECT. WE HOLD THE FACTORY.','تصنيع وتركيب وفك لمشاريعك','واتساب 0594440909')]:
    c=Card(clean(k),1080,1920,safe=(56,250)); c.shade(top=(760,.6),bot=(760,.6)); c.pill(pill,318,36,font=EN if k!='build' else ARB); c.text(h,440,80); c.text(he,548,25,EN,fill=GOLD,track=3)
    c.text(l1,1370,40,ARB); c.text(l2,1442,38,ARB,fill=GOLD)
    c.pill('واتساب 0594440909' if k!='build' else 'أرسل لنا المخطط',1536,38); c.logo(1632,200); c.save(O2+k+'.jpg')
