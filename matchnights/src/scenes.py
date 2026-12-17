import sys,time,os; sys.path.insert(0,'/home/claude/w'); from lib import *
def sit(x,y,rz,hz=.045,cheer=None,s=1):
    g=Guest(sit=True); g.root.location=(x,y,hz); g.root.rotation_euler[2]=math.radians(rz); g.root.scale=(s,)*3; g.arms_(1,cheer if cheer else 8); return g
def stand(x,y,rz,cheer=None,s=1):
    g=Guest(); g.root.location=(x,y,.02); g.root.rotation_euler[2]=math.radians(rz); g.root.scale=(s,)*3; g.arms_(1,cheer if cheer else 5); return g
def put(e,x,y,rz=0,z=.02,s=None):
    e.location=(x,y,z); e.rotation_euler[2]=math.radians(rz)
    if s: e.scale=(s,)*3
    return e
def chair(m):
    e=empty('ch'); box(.3,.3,.05,m,(0,0,.27),e,.024); box(.3,.05,.3,m,(0,.14,.44),e,.024)
    for x in(-.12,.12):
        for y in(-.12,.12): cyl(.011,.26,'goldm',(x,y,.13),e,seg=12)
    return e
def htable(r=.24,h=.42): return ctable(None,r,h)
def cafe():
    stage('#33414A','#3A3A3C','#FFD9A0',900)
    box(5.4,3.6,.02,'wood',(0,.2,.005),None,.004)
    for i in range(18): box(.004,3.6,.022,'dark',(-2.55+i*.3,.2,.006),None,0)
    box(5.4,.2,3.3,'cream',(0,2.0,1.65),None,.02); box(1.5,.06,1.9,'dark',(-1.75,1.88,.97),None,.02); box(1.36,.03,1.76,'led2',(-1.75,1.86,.97),None,.01)
    for i in range(9): box(.6,.95,.045,'teal' if i%2 else 'white',(-2.4+i*.6,1.5,2.75),None,.01).rotation_euler[0]=math.radians(20)
    sc,ball,cz=screen(None,2.3,1.3,1.02); sc.location=(.85,1.72,0); ball.location=(.3,-.07,cz+.1)
    lights(None,-2.6,2.6,-.2,3.05,.2,11)
    for x in(-2.6,2.6): cyl(.028,3.07,'dark',(x,-.2,1.53)); cyl(.12,.04,'dark',(x,-.2,.02))
    for x,y in((-1.45,-.45),(.15,-.15),(1.6,-.55)):
        put(htable(),x,y)
        for a in(-62,62):
            r=math.radians(a); px,py=x+.46*math.sin(r),y-.1+.1*math.cos(r); rz=-90 if a>0 else 90
            put(chair('terra' if x<0 else 'teal'),px,py,rz+(18 if a>0 else -18)*-1)
    sit(-1.45-.40,-.42,62,.02); sit(-1.45+.42,-.42,-62,.02,150); sit(.15-.40,-.12,62,.02,145); sit(1.6+.42,-.52,-62,.02); 
    put(plant(None),-2.45,-1.1,s=1.5); put(plant(None),2.45,-1.15,s=1.5); stand(-.75,-.95,-150)
    cam((0,-11.5,2.6),(0,0,1.36),70)
def majlis():
    stage('#4A2E22','#3B2A1E','#FFD9A0',500)
    box(5.2,.2,3.2,'sand',(0,1.9,1.6),None,.02)
    for s in(-1,1): box(.2,3.2,3.2,'sand',(s*2.6,.35,1.6),None,.02)
    for i in range(13):  # najdi triangles frieze
        c=cyl(.13,.05,'cream',(-2.28+i*.38,1.79,2.86),None,seg=3); c.rotation_euler=(math.pi/2,0,0); c.rotation_euler[1]=0
    box(4.6,2.8,.02,'sadu',(0,.1,.01),None,.005)
    for k,y in enumerate((-1.15,-.95,1.15,1.35)): box(4.6,.05,.022,['cream','goldm'][k%2],(0,y,.0105),None,0)
    for i in range(12): 
        c=box(.17,.17,.023,'cream' if i%2 else 'goldm',(-2.05+i*.373,.1,.011),None,0); c.rotation_euler[2]=math.pi/4
    sc,ball,cz=screen(None,2.5,1.4,.95); sc.location=(0,1.62,0); ball.location=(.5,-.07,cz-.1)
    def seat(x,y,rz,L):
        e=empty('se'); box(L,.56,.16,'sadu2',(0,0,.08),e,.05); box(L,.14,.34,'sadu',(0,.22,.28),e,.05)
        n=max(2,int(L/.62))
        for i in range(n): box(.05,.565,.162,'cream',(-L/2+(i+.5)*L/n,0,.081),e,.004); 
        for i in range(n-1): box(.14,.36,.2,'cream',(-L/2+(i+1)*L/n,-.02,.25),e,.06)
        put(e,x,y,rz); return e
    seat(-2.1,.1,90,2.5); seat(2.1,.1,-90,2.5)
    for y,c in((-.65,None),(.02,150),(.75,None)): sit(-2.02,y,90,-.07,c)
    for y,c in((-.6,145),(.1,None)): sit(2.02,y,-90,-.07,c)
    box(1.2,.6,.16,'wood',(0,-.25,.12),None,.03)
    # dallah and finjans
    for x in(-.25,):
        cyl(.075,.13,'goldm',(x,-.25,.27),None,r2=.045); sph(.048,'goldm',(x,-.25,.345)); cyl(.02,.07,'goldm',(x,-.25,.395),None,r2=.004); tube([(x+.05,-.25,.30),(x+.11,-.25,.35),(x+.15,-.25,.36)],.011,'goldm'); tube([(x-.05,-.25,.34),(x-.12,-.25,.33),(x-.11,-.25,.25),(x-.06,-.25,.23)],.010,'goldm')
    for i in range(4): cyl(.02,.04,'white',(.02+i*.1,-.25+.06*(i%2),.22),None,r2=.03)
    put(plant(None),-2.25,1.55,s=1.4); put(plant(None),2.25,1.55,s=1.4)
    cam((0,-11.3,2.9),(0,0,1.28),70)
def lawn():
    stage('#20303C','#26342A','#BFD6E8',700)
    box(5.6,4.0,.03,'turf',(0,.2,.0),None,.01)
    for i in range(7): box(.4,3.98,.032,'turf2',(-2.4+i*.8,.2,.0),None,0)
    sc,ball,cz=screen(None,3.1,1.74,.9); sc.location=(0,1.95,0); ball.location=(-.6,-.07,cz+.2)
    lights(None,-2.65,2.65,.9,3.3,.22,11); lights(None,-2.65,2.65,-.7,3.45,.24,11)
    for x in(-2.65,2.65):
        for y,h in((.9,3.32),(-.7,3.47)): cyl(.03,h,'dark',(x,y,h/2)); cyl(.12,.04,'dark',(x,y,.03))
    def bean(x,y,m,rz):
        e=empty('bb'); sph(.26,m,(0,0,.15),e,(1,1.08,.62)); sph(.17,m,(0,.15,.30),e,(1.15,.75,1)); put(e,x,y,rz); return e
    for x,y,m,rz,c in((-1.75,-.35,'teal',48,None),(-1.1,.35,'terra',38,150),(1.1,.35,'goldm2',-38,None),(1.75,-.35,'teal',-48,145)):
        bean(x,y,m,rz); sit(x,y,rz,-.02,c)
    box(1.7,.95,.02,'sadu',(0,-.75,.03),None,.005); [box(1.7,.04,.022,'cream',(0,-.75+k,.0305),None,0) for k in(-.35,.35)]
    stand(-.35,-.7,25,140,.72); stand(.3,-.78,-20,150,.66); sit(2.15,-1.15,-60,-.07); p=put(pouf('cream'),2.15,-1.15); put(ctable(None,.2,.24),1.6,-1.2); put(ctable(None,.2,.24),-1.55,-1.15)
    put(plant(None),-2.35,1.6,s=1.5); put(plant(None),2.35,1.6,s=1.5)
    cam((0,-11.8,3.0),(0,0,1.42),70)
if __name__=='__main__':
    names,pc,sp,out=sys.argv[1].split(','),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; os.makedirs(out,exist_ok=True)
    for n in names:
        random.seed(2); reset(); mat('led2','#E9B46A',.5,0,.55); mat('sadu2','#6E1A20',.85); mat('goldm2','#E0B04A',.8,sheen=.3)
        globals()[n](); setup(1080,1350,sp,False); s=C.scene; s.render.resolution_percentage=pc; s.cycles.max_bounces=5; s.cycles.adaptive_threshold=.02 if sp>40 else .1
        t=time.time(); s.render.filepath=f'{out}/{n}.png'; bpy.ops.render.render(write_still=True); print('B',n,round(time.time()-t),flush=True)
