import sys,time,os; sys.path.insert(0,'/home/claude/w'); from lib import *
from mathutils import Vector
def person(x,y,rz=0,deg=6):
    g=Guest(); g.root.location=(x,y,0); g.root.rotation_euler[2]=rz; g.root.scale=(1.72,)*3; g.arms_(1,deg); return g
def hall(bg='#2A2420',floor='#3B3530',acc='#FFE2B8'):
    s=C.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree.nodes['Background']; n.inputs[0].default_value=hexc('#E9EEF5'); n.inputs[1].default_value=.2
    mat('hfloor',floor,.28); mat('hwall',bg,.9); box(80,80,.1,'hfloor',(0,0,-.05),None,0); box(80,.1,30,'hwall',(0,14,15),None,0)
    for a in (area((-6,-9,7.5),(0,0,1.4),4,760,'#FFF7EC'),area((7,-6,5),(0,0,1.4),4,260,'#EAF1FF'),area((0,-1,6.2),(0,0,0),5,300,acc),area((3,7,6.5),(0,0,2),4,360,acc)): a.visible_glossy=False
def deck(w,d,m='fl',h=.1,led='led'):
    box(w,d,h,m,(0,0,h/2),None,.01); 
    if led: box(w+.03,d+.03,.02,led,(0,0,.012),None,0)
def counter(x,y,rz,m,top='white',w=1.5,h=1.05):
    e=empty('ct'); box(w,.6,h,m,(0,0,h/2+.1),e,.12); box(w+.08,.68,.05,top,(0,0,h+.12),e,.02); box(w-.1,.02,.03,'led',(0,-.31,.18),e,0); e.location=(x,y,0); e.rotation_euler[2]=rz; return e
def wallp(x,y,w,h,m,t=.14,rz=0,z=.1,bev=.02): return box(w,t,h,m,(x,y,z+h/2),None,bev,rz)
def scr(x,y,z,w,h,c1,c2,rz=0):
    """abstract LED wall: diagonal bands"""
    e=empty('scr'); box(w+.06,.06,h+.06,'dark',(0,.02,0),e,.01); mat('s1'+c1,c1,.5,0,.9); mat('s2'+c2,c2,.5,0,1.0); box(w,.02,h,'s1'+c1,(0,-.02,0),e,0)
    for i in range(5):
        r=h*(.12+.09*i); t=tube([(w*.18+r*math.cos(a*math.pi/32),-.036,-h*.05+r*math.sin(a*math.pi/32)) for a in range(64) ],.012+.004*i,'s2'+c2,e,True)
    e.location=(x,y,z); e.rotation_euler[2]=rz; return e
def spots(x0,x1,y,z,n):
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n; 
        l=bpy.data.lights.new('s','SPOT'); l.energy=45; l.spot_size=1.1; l.spot_blend=.7; l.color=hexc('#FFE6C2')[:3]; o=bpy.data.objects.new('s',l); C.scene.collection.objects.link(o); o.location=(x,y-.05,z-.1); o.rotation_euler=(Vector((x,y+1.3,0))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def base():
    reset(); mat('trusslight','#FFF4E0',.5,0,2.2); mat('led','#FFE0B0',.5,0,5); mat('fl','#C9A878',.5); M['white'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=hexc('#E6E0D6'); mat('steel','#B9BDC2',.3,.9); mat('mirror','#E8ECEF',.05,1)
def arm(x,y,rz,m): 
    e=sofa(m,None,.75,'cream'); e.scale=(1.35,)*3; e.location=(x,y,.1); e.rotation_euler[2]=rz; return e
def lowt(x,y): e=ctable(None,.2,.24); e.scale=(1.6,)*3; e.location=(x,y,.1)
def ptree(x,y,s=2.0): e=plant(None,s); e.location=(x,y,.1)

def nrf():
    hall('#26302E','#3A3B38'); mat('a','#0E6A5B',.6); mat('b','#F1E7D6',.6); deck(7,5)
    wallp(0,2.3,7,3.6,'b'); wallp(-3.4,.6,.14,3.6,'a') ; box(.14,3.5,3.6,'a',(-3.43,.6,1.9),None,.02)
    # giant shopping bag
    e=empty('bag'); box(1.7,.85,2.1,'terra',(0,0,1.05),e,.03); box(1.5,.02,.02,'cream',(0,-.43,1.75),e,0)
    for yy in(-.3,.3): tube([( .42*math.cos(math.radians(a)),yy,2.1+.62*math.sin(math.radians(a))) for a in range(0,181,9)],.035,'goldm',e)
    e.location=(-1.75,.4,.1); e.rotation_euler[2]=.32
    for k in range(4):
        box(2.4,.34,.05,'wood',(1.95,2.02,.75+k*.62),None,.01); box(2.4,.02,.025,'led',(1.95,1.86,.72+k*.62),None,0)
        for j in range(6): (box if (j+k)%3 else cyl)(*((.2,.2,.3,['teal','terra','cream','goldm'][(j+k)%4],(1.0+j*.38,2.0,.93+k*.62),None,.02) if (j+k)%3 else (.09,.34,['goldm','teal'][(j)%2],(1.0+j*.38,2.0,.95+k*.62))))
    box(7,.5,.5,'a',(0,2.0,3.55),None,.04); counter(1.2,-1.4,.0,'a'); scr(-1.0+.2,2.2,2.1,1.5,2.2,'#0B4A40','#E8C078')
    person(2.5,-.3,-.5); person(.2,-.2,.5); person(1.2,-.75,3.14); ptree(3.1,-1.9); spots(-3,3,.4,3.9,5); cam((-5.6,-12.2,3.1),(-.05,.2,1.62),50)
def jcon():
    hall('#2B2724','#4A4640'); mat('a','#E2742A',.5); mat('b','#8B8D8F',.85); mat('br','#B4593A',.85); deck(7,5,'b')
    for x in(-3.3,-1.1,1.1,3.3):
        for y in(-2.2,2.2):
            box(.14,.14,3.9,'a',(x,y,2.05),None,.01)
    for y in(-2.2,2.2): box(6.8,.16,.22,'a',(0,y,3.95),None,.01)
    for x in(-3.3,-1.1,1.1,3.3): box(.16,4.5,.22,'a',(x,0,3.95),None,.01)
    for k in range(13): tube([(-3.3+k*.5,-2.2,3.85),(-3.05+k*.5,-2.2,3.5),(-2.8+k*.5,-2.2,3.85)],.022,'steel')
    box(6.8,.05,.06,'steel',(0,-2.2,3.48),None,0)
    wallp(0,2.2,6.6,3.1,'cream')
    for r in range(11):
        for c in range(8): box(.36,.14,.16,'br',(-3.05+c*.385+(r%2)*.19,2.08,.22+r*.185),None,.012)
    tube([(1.9,-.3,3.9),(1.9,-.3,2.75)],.02,'dark'); box(.34,.22,.34,'goldm',(1.9,-.3,2.65),None,.05); tube([(1.9+.17*math.cos(math.radians(a)),-.3,2.28+.17*math.sin(math.radians(a))) for a in range(110,-171,-14)],.045,'goldm')
    box(1.9,.9,.75,'dark',(1.8,.1,.48),None,.03)
    for i,(h,w) in enumerate(((.9,.22),(1.25,.2),(.7,.25),(1.05,.18))): box(w,w,h,'white',(1.2+i*.4,.1+.12*(i%2),.86+h/2),None,.01)
    scr(1.75,2.08,2.0,2.3,1.4,'#3A3F45','#F2A25C'); counter(-1.7,-1.3,.15,'a','cream'); person(-1.7,-.55,0.1); person(.25,-.2,-.9); person(2.9,-1.1,.6); spots(-3,3,-.6,3.7,5); cam((-5.9,-12.0,3.0),(-.05,.1,1.75),50)
def city():
    hall('#1F2B33','#34393C','#FFE9CC'); mat('a','#1C5D78',.5); mat('sea','#2A8FA8',.12); mat('b','#F3ECE0',.6); deck(7.4,5.2)
    wallp(0,2.4,7.4,3.7,'b')
    for i in range(22): box(.08,.16,3.7-abs(i-10.5)*.11,'wood',(-3.5+i*.333,2.28,.1+(3.7-abs(i-10.5)*.11)/2),None,.01)
    box(3.5,2.1,.8,'dark',(.2,-.2,.5),None,.05); box(3.4,2.0,.04,'sand',(.2,-.2,.93),None,.01); box(3.4,.62,.045,'sea',(.2,-.88,.935),None,.005)
    random.seed(7)
    for i in range(9):
        for j in range(3):
            h=random.choice([.18,.26,.4,.62,.85]) if j else random.choice([.12,.2,.3]); box(.2,.2,h,'white',(-1.2+i*.34,-.3+j*.36,.95+h/2),None,.012)
            if h>.5: box(.21,.21,.02,'goldm',(-1.2+i*.34,-.3+j*.36,.95+h),None,0)
    for i in range(12): sph(.045,'leaf',(-1.3+i*.28,-.52,.99),seg=10)
    # floating halo
    tube([(.2+2.1*math.cos(a*math.pi/40),-.2+1.25*math.sin(a*math.pi/40),3.3) for a in range(80)],.06,'goldm',None,True); tube([(.2+2.1*math.cos(a*math.pi/40),-.2+1.25*math.sin(a*math.pi/40),3.22) for a in range(80)],.03,'led',None,True)
    for a in(40,140,220,320): tube([(.2+2.1*math.cos(math.radians(a)),-.2+1.25*math.sin(math.radians(a)),3.3),(.2+2.1*math.cos(math.radians(a)),-.2+1.25*math.sin(math.radians(a)),9)],.008,'steel')
    arm(-2.7,.9,.9,'teal'); arm(3.0,1.0,-.9,'teal'); lowt(-2.05,.35); person(-1.1,-1.75,2.7); person(1.4,-1.85,3.3); person(2.6,-.5,-1.2); ptree(3.35,-2.0); ptree(-3.35,-2.0); spots(-3,3,.2,4.1,5); cam((-5.2,-12.4,4.0),(0,.1,1.5),50)
def leap():
    hall('#15172A','#22243A','#BFD0FF'); mat('a','#1B1F4B',.35); mat('neon','#6F7BFF',.5,0,5); mat('cyan','#38E1E8',.5,0,4); mat('w','#E9ECF6',.4); deck(7,5.2,'a',led='neon')
    for k in range(6):
        y=2.3-k*.72; r=1.75+k*.07
        pts=poly_rr(-r,r,.1,3.3+k*.13,1.0,.05,10); o=tube([(x-1.1,y,z) for x,z in pts],.085,'w',None,True); tube([(x*.965-1.1,y-.03,.1+(z-.1)*.965+.04) for x,z in pts],.028,'neon' if k%2 else 'cyan',None,True)
    scr(-1.1,2.45,1.75,3.0,2.8,'#14184A','#6FE7F0'); wallp(2.25,2.3,2.3,3.6,'a'); scr(2.25,2.2,2.1,1.8,2.4,'#2B1F6B','#9CA6FF')
    sph(.52,'mirror',(2.2,.2,1.75)); cyl(.42,.95,'w',(2.2,.2,.58),bev=.05); tube([(2.2+.8*math.cos(a*math.pi/30),.2+.8*math.sin(a*math.pi/30),1.75+.22*math.cos(a*math.pi/30)) for a in range(60)],.02,'cyan',None,True)
    counter(2.3,-1.7,-.1,'a','w'); person(-1.2,.4,3.14); person(2.4,-.95,0); person(-.2,-1.6,2.5); person(.9,-.5,-1.0); cam((-4.6,-12.6,2.7),(.05,.1,1.7),50)
def cphi():
    hall('#2A3134','#555B5E','#FFFFFF'); mat('a','#1E8A86',.45); mat('b','#DDE2E2',.45); mat('fw','#AEB8B9',.3); deck(7.2,5.2,'fw',led='led')
    pts=poly_rr(-3.5,3.5,.1,3.9,.9,.05,12); 
    wallp(0,2.4,7.0,3.7,'b',bev=.05); box(7.0,.7,.45,'b',(0,2.1,3.72),None,.18)
    e=empty('cap'); 
    for m_,z0,s in(('a',1.05,1),('b',1.05,-1)):
        cyl(.62,1.0,m_,(0,0,s*.5),e,bev=.001); sph(.62,m_,(0,0,s*1.0),e,(1,1,1))
    cyl(.635,.06,'goldm',(0,0,0),e); e.location=(-1.7,.1,1.75); e.rotation_euler=(.0,.5,.2); cyl(.75,.28,'b',(-1.7,.1,.24),bev=.06); cyl(.05,.5,'steel',(-1.7,.1,.5))
    for k in range(5): sph(.09,['a','goldm','b'][k%3],(-2.6+.35*k,-.75+.1*(k%2),.19),None,(1,1.7,1)) 
    # meeting room
    for x in(1.35,3.35): box(.06,2.4,2.5,'fw',(x,1.1,1.35),None,.01)
    box(2.06,2.4,.08,'b',(2.35,1.1,2.64),None,.02); box(.9,.06,2.5,'a',(1.8,-.1,1.35),None,.01); cyl(.5,.06,'b',(2.4,1.0,.85),bev=.02); cyl(.07,.75,'steel',(2.4,1.0,.48)); 
    for a in(0,2.1,4.2): q=pouf('teal',None); q.scale=(1.7,)*3; q.location=(2.4+.72*math.cos(a),1.0+.6*math.sin(a),.1)
    scr(-.2,2.3,2.0,1.3,1.9,'#DDF1EF','#1E8A86'); counter(.4,-1.6,.05,'b','a'); person(.4,-.9,0); person(-.5,-.4,1.0); person(2.0,-1.3,-.6); ptree(3.2,-1.9); ptree(-3.2,1.6); spots(-3,3,.2,4.1,5); cam((-5.2,-12.4,3.0),(-.05,.1,1.65),50)
def big5():
    hall('#2A2B2C','#454545'); mat('a','#1F3A5F',.5); mat('stone','#CFC6B8',.6); mat('stone2','#8C8377',.7); mat('corten','#9A4B28',.75); deck(7.2,5.2,'stone2')
    random.seed(3); pal=['stone','corten','a','wood','cream','stone2','steel']
    for r in range(4):
        for c in range(8): 
            t=random.uniform(.08,.34); box(.84,t,.86,pal[(r*3+c*2+(c*r)%3)%7],(-3.06+c*.875,2.35-t/2,.55+r*.885),None,.012)
    for i in range(15): box(.07,.55,3.5,'wood',(-3.45,-1.9+i*.22,1.85),None,.008,.5)
    for k,(x,m_) in enumerate(((.4,'stone'),(1.3,'corten'),(2.2,'a'))): box(.7,.7,.5+k*.28,'cream',(x,.45,.1+(.5+k*.28)/2),None,.02); box(.46,.46,.46,m_,(x,.45,.1+.5+k*.28+.24),None,.015,.5)
    box(7.2,5.2,.12,'dark',(0,0,4.05),None,.02) if False else None
    for y in(-2.4,2.4): box(7.2,.18,.18,'dark',(0,y,4.1),None,.01)
    for x in(-3.5,0,3.5): box(.18,4.8,.18,'dark',(x,0,4.1),None,.01)
    for x in(-3.5,3.5): box(.18,.18,4.0,'dark',(x,-2.4,2.1),None,.01)
    counter(-1.6,-1.5,.12,'a','wood'); person(-1.6,-.8,.1); person(1.3,-.6,3.14); person(2.9,-.7,-.9); spots(-3,3,-.3,3.95,6); ptree(3.2,-1.8) ; cam((-5.2,-12.4,3.0),(-.05,.1,1.72),50)
def sea():
    hall('#2A1F33','#3A2F42','#FFDDB0'); mat('a','#7A2E8E',.45); mat('y','#F2B632',.45); mat('p','#E8546B',.45); mat('tq','#1FA7A3',.45); deck(7.2,5.2,'a',led='bulb')
    wallp(0,2.4,7.2,3.4,'a'); 
    for i in range(9): box(.4,.04,3.4,'y' if i%2 else 'p',(-3.2+i*.8,2.31,1.8),None,0)
    # ferris wheel
    cx,cz,R=-1.55,2.35,1.55
    for yy in(.25,.85):
        tube([(cx+R*math.cos(a*math.pi/30),yy,cz+R*math.sin(a*math.pi/30)) for a in range(60)],.045,'y',None,True)
        for a in range(5): tube([(cx+R*math.cos(a*math.pi/5),yy,cz+R*math.sin(a*math.pi/5)),(cx-R*math.cos(a*math.pi/5),yy,cz-R*math.sin(a*math.pi/5))],.022,'white')
        for s in(-1,1): tube([(cx,yy+(.12 if yy>.5 else -.12),cz),(cx+s*1.05,yy+(.12 if yy>.5 else -.12),.1)],.05,'tq')
        for a in range(20): sph(.04,'bulb',(cx+R*math.cos(a*math.pi/10),yy-.05,cz+R*math.sin(a*math.pi/10)),seg=10)
    tube([(cx,.05,cz),(cx,1.05,cz)],.11,'goldm')
    for a in range(10): x,z=cx+R*math.cos(a*math.pi/5),cz+R*math.sin(a*math.pi/5); sph(.2,['p','tq','y','white'][a%4],(x,.55,z-.2),None,(1,1,.8)); cyl(.2,.04,'white',(x,.55,z-.19))
    # ticket kiosk
    cyl(.75,1.1,'p',(1.9,.2,.65),bev=.03); cyl(.8,.05,'white',(1.9,.2,1.22))
    for a in range(6): cyl(.03,1.15,'goldm',(1.9+.68*math.cos(a*math.pi/3),.2+.68*math.sin(a*math.pi/3),1.8))
    cyl(1.05,.7,'y',(1.9,.2,2.7),r2=.05,bev=.01); sph(.1,'goldm',(1.9,.2,3.08))
    for a in range(16): sph(.045,'bulb',(1.9+1.03*math.cos(a*math.pi/8),.2+1.03*math.sin(a*math.pi/8),2.34),seg=10)
    person(1.6,-1.0,3.14); person(2.75,-.9,2.6); person(.1,-.9,.5,130); person(-3.0,-.6,-.5); spots(-3,3,-.2,4.1,5); cam((-5.0,-12.4,2.9),(0,.1,1.85),50)
def beau():
    hall('#3A2628','#5A4240','#FFE3D2'); mat('a','#D98C86',.45); mat('b','#E9D3C7',.5); mat('r','#B3263A',.35); mat('fb','#C9A79A',.4); deck(7.2,5.2,'fb')
    wallp(0,2.4,7.2,3.7,'b')
    for k in range(5):
        pts=[(1.5*math.cos(math.radians(a))*(1+.0*k),2.28-k*.05,1.55+1.95*math.sin(math.radians(a))) for a in range(0,181,6)]
    for i,x in enumerate((-2.6,-1.55,-.5)):
        e=extr([[( -.42,.1)]+[(.42*-math.cos(math.radians(a)),2.3+.42*math.sin(math.radians(a))) for a in range(0,181,9)]+[(.42,.1)]],.1,.01,'a',None,'arch',y=2.26)
        e.location.x=x
        for z in(.75,1.35,1.95): box(.74,.28,.04,'goldm',(x,2.08,z),None,.008); [cyl(.06,.24,['r','b','goldm'][(j+i)%3],(x-.22+j*.22,2.06,z+.14)) for j in range(3)]
    # giant lipstick
    cyl(.62,1.15,'dark',(2.0,.45,.68),bev=.04); cyl(.54,.62,'goldm',(2.0,.45,1.5),bev=.03); cyl(.44,.95,'r',(2.0,.45,2.2),bev=.02); s_=sph(.44,'r',(2.0,.45,2.66),None,(1,1,1.15))
    # vanity
    box(1.9,.6,.06,'goldm',(-1.6,-.35,.95),None,.02); 
    for s in(-1,1): box(.06,.5,.85,'goldm',(-1.6+s*.85,-.35,.52),None,.01)
    for s in(-.45,.45):
        c=cyl(.36,.05,'mirror',(-1.6+s,-.2,1.45)); c.rotation_euler=(math.pi/2,0,0); tube([(-1.6+s+.38*math.cos(a*math.pi/20),-.22,1.45+.38*math.sin(a*math.pi/20)) for a in range(40)],.022,'bulb',None,True)
    for s in(-.45,.45): q=pouf('terra',None); q.scale=(1.8,)*3; q.location=(-1.6+s,-1.0,.1)
    counter(.7,-1.6,-.05,'a','b',1.3); person(.7,-.95,0); person(-.45,-1.5,2.4); person(3.0,-1.2,-.6); ptree(-3.2,-1.9); ptree(3.25,-1.95); spots(-3,3,.2,4.1,5); cam((-5.0,-12.4,3.0),(0,.1,1.65),50)
def build():
    hall('#2B2621','#4B4640','#FFE2B8'); mat('a','#C8A05A',.45,.2); mat('b','#EDE3D2',.6); mat('crate','#B98D5A',.8); mat('tape','#2E7BC4',.7)
    deck(6.6,4.8,'fl',led='dark')
    for x in(-3.1,-1.0,1.1,3.1): box(.1,.1,3.6,'steel',(x,2.2,1.9),None,.006)
    for z in(1.3,2.5,3.65): box(6.3,.08,.08,'steel',(0,2.2,z),None,.006)
    box(2.05,.1,3.5,'b',(-2.05,2.08,1.85),None,.015); p=box(2.05,.1,3.5,'a',(.05,1.75,1.9),None,.015); p.rotation_euler[0]=.12
    pts=poly_rr(-.5,.5,0,.65,.205,.018); hole=poly_rr(-.36,.36,.215,.44,.075,.012)[::-1]
    for k,(x,y,rz) in enumerate(((2.5,.9,-.35),(2.62,.6,-.35))): q=box(1.5,.07,2.4,['b','a'][k],(x,y,1.35),None,.01,rz); q.rotation_euler[0]=.16
    for x,y,z,s_ in((-2.6,-1.5,.1,.75),(-1.75,-1.65,.1,.62),(-2.4,-1.5,.85,.5),(3.9,-1.7,0,.8)):
        e=empty('cr'); box(s_,s_,s_,'crate',(0,0,s_/2),e,.01); 
        for zz in(.08,.92): box(s_+.03,s_+.03,s_*.1,'wood',(0,0,s_*zz),e,.005)
        e.location=(x,y,z); e.rotation_euler[2]=.12*x
    # ladder
    for x in(-.32,.32): tube([(-2.2+x,1.3,.1),(-2.2+x*.8,1.75,2.7)],.03,'goldm')
    for k in range(8): t=k/8+.06; tube([(-2.2-.32*(1-.2*t),1.3+.45*t,.1+2.6*t),(-2.2+.32*(1-.2*t),1.3+.45*t,.1+2.6*t)],.018,'goldm')
    d=Dal(); d.pose(1,x=0,y=0,face='happy',L=(-.62,-.02,1.0),la=-20,R=(.78,-.02,.42),ra=150); d.root.scale=(1.75,)*3; d.root.location=(.75,-.9,.1); d.root.rotation_euler[2]=.22
    g=person(-1.15,.75,2.6,100); person(2.2,-.7,-.4)
    spots(-3,3,-.2,4.2,5); cam((-5.0,-12.4,3.0),(0,.1,1.7),50)
if __name__=='__main__':
    names,pc,sp,out=sys.argv[1].split(','),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; os.makedirs(out,exist_ok=True)
    for n in names:
        base(); globals()[n](); setup(1080,1350,sp,False); s=C.scene; s.render.resolution_percentage=pc; s.cycles.max_bounces=6; s.cycles.adaptive_threshold=.02 if sp>40 else .1
        t=time.time(); s.render.filepath=f'{out}/{n}.png'; bpy.ops.render.render(write_still=True); print('B',n,round(time.time()-t),flush=True)
