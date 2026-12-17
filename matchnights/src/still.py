import sys,time,os; sys.path.insert(0,'/home/claude/w'); from lib import *
random.seed(4); reset(); stage(); setup(1080,1920,9,True)
END=258
def cl(t): return max(0,min(1,t))
def ez(t): t=cl(t); return t*t*(3-2*t)
def back(t): t=cl(t); c=1.9; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def bounce(t):
    t=cl(t); n,d=7.5625,2.75
    if t<1/d: return n*t*t
    if t<2/d: t-=1.5/d; return n*t*t+.75
    if t<2.5/d: t-=2.25/d; return n*t*t+.9375
    t-=2.625/d; return n*t*t+.984375
OUT=244
def pop(o,f0,dur=9,out=OUT,base=1):
    for f in range(1,END+1):
        v=back((f-f0)/dur) if f>=f0 else 0
        if f>out: v*=1-ez((f-out)/8)
        o.scale=(max(v,.0001)*base,)*3; o.keyframe_insert('scale',frame=f); h=v<.001; o.hide_render=h
        for c in o.children_recursive: c.hide_render=h; c.keyframe_insert('hide_render',frame=f)
root=empty('zone')
# turf
tf=empty('turf',root,(0,.15,0)); N=8; TW,TD=3.9,2.9
box(TW,TD,.02,'cream',(0,0,.008),tf,.008)
for i in range(N): box((TW-.12)/N+.001,TD-.12,.02,'turf' if i%2 else 'turf2',(-(TW-.12)/2+(TW-.12)/N*(i+.5),0,.016),tf,0)
pop(tf,62,10)
G=.026
s1=sofa('teal',root,1.25); s1.location=(-1.28,.12,G); s1.rotation_euler[2]=math.radians(52); pop(s1,66)
s2=sofa('terra',root,1.25); s2.location=(1.28,.12,G); s2.rotation_euler[2]=math.radians(-52); pop(s2,71)
p1=pouf('cream',root); p1.location=(-1.28,-.95,G); pop(p1,76); p2=pouf('cream',root); p2.location=(1.28,-.95,G); pop(p2,79)
t1=ctable(root,.2); t1.location=(-.68,-.52,G); pop(t1,82); t2=ctable(root,.2); t2.location=(.68,-.52,G); pop(t2,84)
sc,ball,cz=screen(root,2.9,1.62,.98); sc.location=(0,1.45,0)
for f in range(1,END+1):
    z=4.2*(1-bounce((f-106)/16)) if f>=106 else 5
    sc.location=(0,1.45,z); v=1-ez((f-OUT)/8) if f>OUT else 1; sc.scale=(max(v,.0001),)*3; sc.keyframe_insert('location',frame=f); sc.keyframe_insert('scale',frame=f)
    for c in sc.children_recursive: c.hide_render=f<104 or v<.01; c.keyframe_insert('hide_render',frame=f)
l1=lights(root,-2.1,2.1,.6,3.15,.2,9); l2=lights(root,-2.1,2.1,-.3,3.42,.22,9); pop(l1,152,12); pop(l2,156,12)
for x in(-2.1,2.1):
    cyl(.028,3.44,'dark',(x,-.3,1.72),l2); cyl(.028,3.17,'dark',(x,.6,1.585),l1); cyl(.12,.03,'dark',(x,-.3,.015),l2); cyl(.12,.03,'dark',(x,.6,.015),l1)
for k,(x,y,s) in enumerate(((-1.78,1.2,1.35),(1.78,1.2,1.35))): q=plant(root,1); q.location=(x,y,G); pop(q,154+k*4,9,base=s)
# guests standing then seated
st=[]
for k,(x,y,rz) in enumerate(((-1.33,.3,.5),(1.3,.25,-.5),(-1.12,1.15,.35))):
    g=Guest(root); g.root.rotation_euler[2]=rz; g.arms_(1,3)
    for f in range(1,END+1):
        hop=abs(math.sin((f+k*5)*.26))*.02 if f<58 else 0
        v=1 if f<66+k*5 else 1-ez((f-66-k*5)/5); g.root.location=(x,y,hop); g.root.scale=(max(v,.0001),)*3; g.root.keyframe_insert('location',frame=f); g.root.keyframe_insert('scale',frame=f)
        for c in g.root.children_recursive: c.hide_render=v<.01; c.keyframe_insert('hide_render',frame=f)
seats=[(s1,-.3,0,74),(s1,.3,0,80),(s2,0,0,78),(p2,0,0,88)]
SG=[]
for k,(p,dx,dy,f0) in enumerate(seats):
    g=Guest(root,sit=True); rz=p.rotation_euler[2]; 
    if p is p2: rz=math.radians(-150); base=Vector((1.28,-.95,0)); hz=-.02
    else: base=Vector(p.location); hz=.045
    off=Matrix.Rotation(rz,3,'Z')@Vector((dx,-.02,0)); g.root.location=base+off+Vector((0,0,hz)); g.root.rotation_euler[2]=rz
    g.up.rotation_euler[2]=0; pop(g.root,f0)
    for f in range(1,END+1):
        c=ez((f-194)/5)*(1-ez((f-238)/6)); w=math.sin((f-194)*.75+k)*10*c; g.arms_(f,8+c*140+w,0)
        g.up.location=(0,0,g.hip+abs(math.sin((f-194)*.42+k))*.05*c); g.up.keyframe_insert('location',frame=f)
# ball on screen
path=[(140,-1.05,-.45),(156,-.35,.3),(168,.2,-.2),(180,.62,.38),(192,1.28,.02),(258,1.28,.02)]
for f in range(1,END+1):
    for a,b in zip(path,path[1:]):
        if a[0]<=f<=b[0]: t=(f-a[0])/(b[0]-a[0]); t=ez(t); ball.location=(a[1]+(b[1]-a[1])*t,-.07,cz+a[2]+(b[2]-a[2])*t+.1*math.sin(math.pi*t)*(f<193)); break
    else: ball.location=(-1.05,-.07,cz-.45)
    ball.keyframe_insert('location',frame=f)
# confetti
for i in range(80):
    c=box(.062,.008,.04,random.choice(['goldm','white','turf2','terra']),(0,0,0),root,0); x,y=random.uniform(-1.9,1.9),random.uniform(-1,1); d=random.uniform(0,26); sp=random.uniform(.045,.075); ph=random.uniform(0,6)
    for f in range(1,END+1,1):
        on=196+d*.5<f<OUT+4; z=3.4-(f-196-d*.5)*sp; z=max(z,.04); c.hide_render=not on; c.keyframe_insert('hide_render',frame=f)
        if f>190: c.location=(x+.08*math.sin(f*.12+ph),y,z); c.rotation_euler=(f*.2+ph,f*.13,ph) if z>.05 else (1.57,0,ph); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
# Dal
d=Dal(root); Y=-.62
J=[(50,62,.5),(96,108,.55),(140,152,.5),(194,205,.34),(206,217,.34),(218,229,.34),(246,262,2.6)]
for f in range(1,END+1):
    z=0;sq=1;air=0
    for a,b,h in J:
        if a<=f<=b: t=(f-a)/(b-a); z=h*4*t*(1-t); sq=1+.10*math.sin(math.pi*t); air=math.sin(math.pi*t)
        elif a-7<=f<a: sq=1-.20*ez((f-a+7)/7)
        elif b<f<=b+7 and h<2: sq=1-.20*(1-ez((f-b)/7))
    look=math.sin(f*.11)*(f<44); br=math.sin(f*.2)*.012
    hl,hr=Vector((-.71,-.02,.36+br)),Vector((.71,-.02,.36+br)); la,ra=195,165
    up=max(air,ez((f-8)/6)*(1-ez((f-38)/6))*.35, ez((f-188)/6))
    U=Vector((-.70,-.02,1.02+.04*math.sin(f*.8))); la_=-14+9*math.sin(f*.8)
    hl=hl.lerp(U,up); hr=hr.lerp(Vector((-U.x,U.y,U.z)),up)
    la=195+(360+la_-195)*up; ra=165+(0-la_-165)*up
    face='wow' if f<46 else('normal' if f<60 else 'happy')
    d.pose(f,x=0,y=Y,z=z+G*(f>62),rz=look*.22,tilt=look*5,sq=sq,face=face,L=hl,R=hr,la=la,ra=ra,feet=0)
# camera
cm=cam((0,-7.4,1.6),(0,0,.8),78)
for f in range(1,END+1):
    e=ez((f-56)/60); dist=6.9+(10.6-6.9)*e; hz=1.45+.55*e; tz=.86+.62*e
    cm.location=(0,-dist,hz+.25*e); cm.rotation_euler=(Vector((0,0,tz))-Vector(cm.location)).to_track_quat('-Z','Y').to_euler(); cm.keyframe_insert('location',frame=f); cm.keyframe_insert('rotation_euler',frame=f)
for o in bpy.data.objects:
    pass
s=C.scene; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','2')); s.frame_start=1; s.frame_end=END; s.cycles.adaptive_threshold=.1
A=sys.argv[1:]
if A[0] in('p45','p916'):
    s.render.resolution_x=1080; s.render.resolution_y=1350 if A[0]=='p45' else 1920; s.render.use_motion_blur=False; s.render.resolution_percentage=100; s.cycles.samples=64; s.cycles.adaptive_threshold=.02
    s.frame_set(int(A[1])); cm.animation_data_clear(); cm.location=(0,-10.9,2.5); cm.rotation_euler=(Vector((0,0,1.5 if A[0]=='p45' else 1.35))-Vector(cm.location)).to_track_quat('-Z','Y').to_euler(); cm.data.lens=78 if A[0]=='p45' else 76
    s.render.filepath=A[2]; bpy.ops.render.render(write_still=True); sys.exit()
s.render.resolution_percentage=int(A[0]); s.cycles.samples=int(A[1]); out=A[2]; os.makedirs(out,exist_ok=True)
fr=[int(x) for x in A[3].split(',')] if ',' in A[3] else list(range(int(A[3].split('-')[0]),int(A[3].split('-')[1])+1))
if len(A)>4: fr=fr[int(A[4])::2]
for f in fr:
    p=f'{out}/{f:04d}.png'
    if os.path.exists(p): continue
    t=time.time(); s.frame_set(f); s.render.filepath=p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(p+'.tmp.png',p); print('F',f,round(time.time()-t,1),flush=True)
