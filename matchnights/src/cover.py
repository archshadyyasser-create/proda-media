import sys; sys.path.insert(0,'/home/claude/w'); from ds import *
p='/home/claude/w/out/final/hero916.png'
c=Card(p,1080,1920,safe=(60,270)); c.shade(top=(760,.55),bot=(620,.55)); c.text('فان زون جاهز في مكانك',372,92); c.text('A READY FAN ZONE AT YOUR PLACE',492,30,EN,fill=GOLD,track=4)
c.pill('جلسات وشاشة وإضاءة',1452,42); c.logo(1576,230); c.save('/home/claude/w/out/dal_fanzone_cover.jpg')
c=Card(p,1080,1920,safe=(60,250)); c.shade(top=(760,.55),bot=(700,.6)); c.text('دال جهّز الفان زون',360,90); c.text('DAL BUILT THE FAN ZONE',478,30,EN,fill=GOLD,track=5); c.pill('شوف الريل الجديد',1440,42); c.text('واتساب 0594440909',1536,38,ARB); c.logo(1622,220); c.save('/home/claude/w/out/dal_fanzone_story.jpg')
