import bpy, math, mathutils, random
from mathutils import Vector, Matrix
C=bpy.context
def hexc(h):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(((c+.055)/1.055)**2.4 if c>.04045 else c/12.92 for c in v)+(1,)
M={}
def mat(name,col,rough=.5,metal=0,emit=0,coat=0,sheen=0):
    if name in M: return M[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    c=hexc(col); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if coat: b.inputs['Coat Weight'].default_value=coat
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    M[name]=m; return m
def mats():
    mat('gold','#D8B873',.36,.25,coat=.25); mat('goldm','#D9A441',.28,.85); mat('black','#0C0A0A',.35); mat('arm','#1B1817',.45)
    mat('white','#FBF9F6',.5); mat('glove','#FCFBFA',.55); mat('boot','#FAF4E8',.5); mat('sole','#D8A032',.4,.3)
    mat('face','#FFFBF2',.5,0,1.15); mat('teal','#0F6B5C',.7,sheen=.4); mat('terra','#C4552D',.7,sheen=.4); mat('cream','#EFE5D2',.7,sheen=.3)
    mat('wood','#8A5A33',.45); mat('dark','#15110E',.5); mat('turf','#2F7D3C',.95,sheen=.3); mat('turf2','#37904A',.95,sheen=.3)
    mat('pitch','#1C7A3B',.6,0,.55); mat('pitch2','#23893F',.6,0,.55); mat('line','#FFFFFF',.6,0,.9); mat('bulb','#FFC36B',.5,0,9); mat('led','#FFB978',.5,0,4)
    mat('leaf','#2C7A3A',.6); mat('pot','#C4552D',.7); mat('ball','#FFFFFF',.4,0,1.3); mat('sadu','#8E1F26',.8); mat('sand','#D9BE94',.8)
def link(o,m=None,parent=None):
    C.scene.collection.objects.link(o)
    if m: o.data.materials.append(M[m])
    if parent: o.parent=parent
    return o
def empty(n='e',parent=None,loc=(0,0,0)):
    e=bpy.data.objects.new(n,None); C.scene.collection.objects.link(e); e.parent=parent; e.location=loc; return e
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
    return o
def poly_rr(x0,x1,z0,z1,rt,rb,n=14):
    pts=[]
    def arc(cx,cz,r,a0,a1):
        for i in range(n+1):
            a=math.radians(a0+(a1-a0)*i/n); pts.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    arc(x1-rb,z0+rb,rb,-90,0); arc(x1-rt,z1-rt,rt,0,90); arc(x0+rt,z1-rt,rt,90,180); arc(x0+rb,z0+rb,rb,180,270)
    return pts
def extr(loops,depth,bev,m,parent=None,name='x',y=0,res=4):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=depth/2-bev; cu.bevel_depth=bev; cu.bevel_resolution=res
    for L in loops:
        s=cu.splines.new('POLY'); s.points.add(len(L)-1); s.use_cyclic_u=True
        for p,(a,b) in zip(s.points,L): p.co=(a,b,0,1)
    o=bpy.data.objects.new(name,cu); link(o,m,parent); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); return o
def box(sx,sy,sz,m,loc=(0,0,0),parent=None,bev=.03,rot=0,seg=4):
    import bmesh
    me=bpy.data.meshes.new('b'); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('b',me); link(o,m,parent); o.location=loc; o.rotation_euler[2]=rot
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(sx,sy,sz)*.49); b.segments=seg; smooth(o)
    return o
def sph(r,m,loc=(0,0,0),parent=None,sc=(1,1,1),seg=32):
    import bmesh
    me=bpy.data.meshes.new('s'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('s',me); link(o,m,parent); o.location=loc; o.scale=sc; return smooth(o)
def cyl(r,h,m,loc=(0,0,0),parent=None,r2=None,bev=0,seg=48):
    import bmesh
    me=bpy.data.meshes.new('c'); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('c',me); link(o,m,parent); o.location=loc
    b=o.modifiers.new('b','BEVEL'); b.width=bev or min(r,h)*.06; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=.9
    smooth(o); return o
def tube(pts,r,m,parent=None,cyc=False,nurbs=False):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=6; cu.use_fill_caps=True
    s=cu.splines.new('NURBS' if nurbs else 'POLY'); s.points.add(len(pts)-1)
    for p,c in zip(s.points,pts): p.co=(*c,1)
    if nurbs: s.use_endpoint_u=True; s.order_u=4; s.resolution_u=10
    s.use_cyclic_u=cyc
    o=bpy.data.objects.new('t',cu); link(o,m,parent); return o
def capsule(a,b,r,m,parent=None,r2=None):
    e=empty('cap',parent); a=Vector(a); b=Vector(b)
    t=tube([a,b],r,m,e); sph(r,m,a,e,seg=20); sph(r,m,b,e,seg=20); return e
def glove(parent,side):
    """hand pointing +Z from wrist at origin, palm facing -Y"""
    import bmesh
    g=empty('hand',parent); mb=bpy.data.metaballs.new('mb'); mb.resolution=.016; mb.render_resolution=.010; mb.threshold=.1
    o=bpy.data.objects.new('mb'+str(random.random()),mb)
    def el(x,y,z,r):
        e=mb.elements.new(); e.co=(x,y,z); e.radius=r
    for i in range(5):
        for j in (-1,0,1): el(j*.030,0,.055+i*.018,.052)
    for ang,ln,bx in((-27,.085,-.052),(-8,.105,-.018),(12,.1,.02),(32,.08,.052)):
        a=math.radians(ang)
        for k in range(9): el(bx+math.sin(a)*ln*k/8,0,.125+math.cos(a)*ln*k/8,.031)
    for k in range(8): el(side*(.05+.075*k/7),-.004,.06+.045*k/7,.031)
    C.scene.collection.objects.link(o); C.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    h=bpy.data.objects.new('glove',me); link(h,None,g); me.materials.clear(); me.materials.append(M['glove']); smooth(h)
    c=cyl(.058,.05,'glove',(0,0,.012),g,bev=.022); g.scale=(1.32,)*3; return g
class Dal:
    W,H,D=1.0,.65,.30
    def __init__(s,parent=None):
        s.root=empty('dal',parent); s.body=empty('body',s.root,(0,0,.33)); b=s.body
        outer=poly_rr(-.5,.5,0,.65,.205,.018); hole=poly_rr(-.36,.36,.215,.44,.075,.012)[::-1]
        extr([outer,hole],.30,.014,'gold',b,'D')
        extr([poly_rr(-.365,.365,.21,.445,.08,.012)],.20,.004,'black',b,'visor',y=.03)
        s.faces={}
        def rr(cx,cz,w,h,r): return [(x+cx,z+cz) for x,z in poly_rr(-w/2,w/2,-h/2,h/2,r,r,6)]
        def arcband(cx,cz,R,th,a0,a1,n=20):
            o=[(cx+R*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+R*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
            mid=[(cx+(R-th/2),cz)]
            i_=[(cx+(R-th)*math.cos(math.radians(a1+(a0-a1)*i/n)),cz+(R-th)*math.sin(math.radians(a1+(a0-a1)*i/n))) for i in range(n+1)]
            return o+i_
        def smile(cx,cz,w,h,n=16): return [(cx-w/2+w*i/n,cz+h*.42) for i in range(n+1)]+[(cx+w/2*math.cos(math.radians(-180*i/n)),cz+h*.42+h*math.sin(math.radians(-180*i/n))) for i in range(1,n)]
        F={'normal':[rr(-.215,.335,.115,.125,.03),rr(.215,.335,.115,.125,.03),smile(0,.285,.11,.045)],
           'happy':[arcband(-.2,.31,.088,.044,8,172),arcband(.2,.31,.088,.044,8,172),smile(0,.30,.125,.075)],
           'wow':[rr(-.205,.335,.12,.15,.06),rr(.205,.335,.12,.15,.06),rr(0,.296,.058,.062,.029)]}
        for k,L in F.items():
            e=empty('f_'+k,b); 
            for l in L: extr([l],.012,.003,'face',e,'f',y=-.078,res=2)
            s.faces[k]=e
        s.arm={}; s.hand={}; s.leg={}; s.boot={}
        for sd in(-1,1):
            s.arm[sd]=tube([(0,0,i*.1) for i in range(5)],.036,'arm',s.root,nurbs=True); s.hand[sd]=glove(s.root,-sd)
            s.leg[sd]=tube([(0,0,0),(0,0,.2)],.042,'arm',s.root)
            bt=empty('boot',s.root); s.boot[sd]=bt
            cyl(.098,.13,'boot',(0,0,.135),bt,r2=.09); t=cyl(.108,.045,'boot',(0,0,.205),bt,bev=.02)
            sph(.118,'boot',(0,-.075,.09),bt,(1,1.35,.78)); so=cyl(.12,.05,'sole',(0,-.062,.026),bt,bev=.012); so.scale=(1,1.5,1)
    def pose(s,f,x=0,y=0,z=0,rz=0,tilt=0,sq=1,face='happy',L=(-.72,0,.35),R=(.72,0,.35),la=0,ra=0,feet=0):
        """hands given relative to root in body-height units; la/ra = hand rotation about Y (deg, 0=up)"""
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,rz); s.root.keyframe_insert('location',frame=f); s.root.keyframe_insert('rotation_euler',frame=f)
        s.body.location=(0,0,.33-(1-sq)*.16); s.body.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq); s.body.rotation_euler=(0,math.radians(tilt),0)
        for p in('location','scale','rotation_euler'): s.body.keyframe_insert(p,frame=f)
        for k,e in s.faces.items():
            v=1 if k==face else 0.0001; e.scale=(v,1,v) ; e.location=(0,0 if k==face else .3,0 if k==face else .3); e.keyframe_insert('scale',frame=f); e.keyframe_insert('location',frame=f)
        Bm=Matrix.Translation(s.body.location)@s.body.rotation_euler.to_matrix().to_4x4()@Matrix.Diagonal((*s.body.scale,1))
        for sd,H,a in((-1,L,la),(1,R,ra)):
            sh=Bm@Vector((sd*.49,0,.30)); h=Vector(H); d=h-sh; out=Vector((sd*.20,0,0)); 
            ang=math.radians(a); wd=Vector((math.sin(ang),0,math.cos(ang)))
            pts=[sh,sh+out*.75,(sh+h)/2+out*.95,h-wd*.12+out*.12,h]
            for p,c in zip(s.arm[sd].data.splines[0].points,pts): p.co=(*c,1); p.keyframe_insert('co',frame=f)
            g=s.hand[sd]; g.location=h; g.rotation_euler=(0,ang,0); g.keyframe_insert('location',frame=f); g.keyframe_insert('rotation_euler',frame=f)
            hip=Bm@Vector((sd*.23,0,.02)); ft=Vector((sd*.235,0,-feet if False else 0)); 
            s.boot[sd].location=(sd*.235,0,feet); s.boot[sd].rotation_euler=(0,0,sd*.18); s.boot[sd].keyframe_insert('location',frame=f)
            for p,c in zip(s.leg[sd].data.splines[0].points,(hip,Vector((sd*.235,0,.2+feet)))): p.co=(*c,1); p.keyframe_insert('co',frame=f)
class Guest:
    def __init__(s,parent=None,sit=False):
        s.root=empty('g',parent); r=s.root; hip=.27 if sit else .40; s.sit=sit; s.hip=hip
        s.up=empty('up',r,(0,0,hip)); u=s.up
        sph(.125,'white',(0,0,.50),u); 
        for x in(-.042,.042): sph(.018,'black',(x,-.118,.505),u,(1,.6,1.6),12)
        sph(.135,'white',(0,0,.17),u,(.82,.62,1.55))
        s.arms={sd:empty('a',u,(sd*.115,0,.29)) for sd in(-1,1)}
        for sd,a in s.arms.items(): capsule((0,0,0),(0,0,-.24),.036,'white',a)
        for sd in(-1,1):
            if sit: capsule((sd*.06,0,hip),(sd*.07,-.24,hip),.05,'white',r); capsule((sd*.07,-.24,hip),(sd*.07,-.25,.05),.045,'white',r)
            else: capsule((sd*.06,0,hip+.02),(sd*.06,0,.05),.05,'white',r)
    def arms_(s,f,deg,fwd=0):
        for sd,a in s.arms.items(): a.rotation_euler=(math.radians(fwd),math.radians(-sd*deg),0); a.keyframe_insert('rotation_euler',frame=f)
def sofa(m,parent=None,w=.9,cush='white'):
    e=empty('sofa',parent); d=.42
    box(w,d,.16,m,(0,0,.16),e,.05); box(w,.13,.46,m,(0,d/2-.05,.33),e,.06); 
    for s in(-1,1): box(.12,d,.30,m,(s*(w/2-.03),0,.24),e,.055)
    n=max(1,round((w-.2)/.4)); cw=(w-.2)/n
    for i in range(n): box(cw-.012,d-.1,.075,cush,(-(w-.2)/2+cw*(i+.5),-.03,.255),e,.032)
    for x in(-1,1):
        for y in(-1,1): cyl(.014,.09,'goldm',(x*(w/2-.08),y*(d/2-.06),.045),e)
    return e
def pouf(m,parent=None,r=.17): 
    e=empty('p',parent); cyl(r,.2,m,(0,0,.12),e,bev=.06); cyl(r*.9,.02,'goldm',(0,0,.012),e); return e
def ctable(parent=None,r=.2,h=.24):
    e=empty('t',parent); cyl(r,.025,'white',(0,0,h),e,bev=.01); cyl(.065,h-.02,'goldm',(0,0,h/2),e,r2=.02); cyl(.028,.05,'cream',(.06,.02,h+.035),e); cyl(.028,.05,'teal',(-.07,-.03,h+.035),e); return e
def plant(parent=None,s=1):
    e=empty('pl',parent); cyl(.085,.17,'pot',(0,0,.085),e,r2=.11)
    for i in range(11):
        a=i*2.399; ln=.26+.10*((i*7)%5)/5; tip=Vector((math.cos(a)*ln*.65,math.sin(a)*ln*.65,.17+ln)); mid=Vector((math.cos(a)*ln*.2,math.sin(a)*ln*.2,.17+ln*.7))
        l=sph(.5,'leaf',(Vector((0,0,.17))+tip)/2,e,(.055,.012,(tip-Vector((0,0,.17))).length*1.05),16); l.rotation_mode='QUATERNION'; l.rotation_quaternion=(tip-Vector((0,0,.17))).to_track_quat('Z','Y')
    e.scale=(s,)*3; return e
def screen(parent=None,w=2.3,h=1.3,z=.55):
    e=empty('scr',parent); box(w+.1,.09,h+.1,'dark',(0,.03,z+h/2),e,.02); 
    n=8
    for i in range(n): box(w/n+.001,.02,h,'pitch' if i%2 else 'pitch2',(-w/2+w/n*(i+.5),-.025,z+h/2),e,0)
    L=.012; y=-.04; cz=z+h/2
    def ln(x0,z0,x1,z1): box(abs(x1-x0)+L,.006,abs(z1-z0)+L,'line',((x0+x1)/2,y,(z0+z1)/2),e,0)
    a,b=w/2-.07,h/2-.07
    for s in(-1,1): ln(-a,cz+s*b,a,cz+s*b); ln(s*a,cz-b,s*a,cz+b); ln(s*(a-.3),cz-.36,s*(a-.3),cz+.36); ln(s*(a-.3),cz+.36,s*a,cz+.36); ln(s*(a-.3),cz-.36,s*a,cz-.36); ln(s*(a-.12),cz-.17,s*(a-.12),cz+.17); ln(s*(a-.12),cz+.17,s*a,cz+.17); ln(s*(a-.12),cz-.17,s*a,cz-.17)
    ln(0,cz-b,0,cz+b)
    t=tube([(.2*math.cos(k*math.pi/24),y,cz+.2*math.sin(k*math.pi/24)) for k in range(48)],L/2,'line',e,True)
    for s in(-1,1): box(.07,.07,z+h+.12,'dark',(s*(w/2+.1),.05,(z+h+.12)/2),e,.01); box(.3,.4,.04,'dark',(s*(w/2+.1),.05,.02),e,.01)
    ball=sph(.045,'ball',(0,-.07,cz),e); return e,ball,cz
def lights(parent,x0,x1,y,z,sag=.22,n=9):
    e=empty('str',parent); f=lambda t:(x0+(x1-x0)*t,y,z-sag*4*t*(1-t))
    tube([f(i/30) for i in range(31)],.006,'dark',e)
    for i in range(n): p=f((i+.5)/n); sph(.032,'bulb',(p[0],p[1],p[2]-.045),e,seg=16); cyl(.014,.03,'dark',(p[0],p[1],p[2]-.012),e,seg=12)
    return e
def area(loc,tgt,size,power,col='#FFFFFF',sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=hexc(col)[:3]
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); C.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def stage(bg='#574022',floor='#46341D',glow='#FFDFA8',spot=1500):
    s=C.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=hexc('#FFF1DC'); w.node_tree.nodes['Background'].inputs[1].default_value=.42
    mat('floor',floor,.36); mat('wall',bg,.9)
    box(60,60,.1,'floor',(0,0,-.05),None,0); box(60,.1,30,'wall',(0,7,15),None,0)
    sp=bpy.data.lights.new('sp','SPOT'); sp.energy=spot; sp.spot_size=1.05; sp.spot_blend=1; sp.color=hexc(glow)[:3]; sp.shadow_soft_size=1
    o=bpy.data.objects.new('sp',sp); C.scene.collection.objects.link(o); o.location=(0,.8,6.5); o.rotation_euler=(Vector((0,7,2.4))-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
    for a in (area((-2.4,-6.5,4.4),(0,0,.6),3,520,'#FFF8EF'),area((4,-4,2.8),(0,0,.6),2.5,130,'#FFF0DC'),area((1.5,3.2,4.6),(0,0,.8),1.8,150,'#FFE3B8')): a.visible_glossy=False
def cam(loc,tgt,lens=50,shift_y=0):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('cam',c); C.scene.collection.objects.link(o); C.scene.camera=o; c.lens=lens; c.sensor_fit='HORIZONTAL'; c.shift_y=shift_y
    o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def setup(w=1080,h=1920,spp=24,blur=True):
    s=C.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05
    s.cycles.max_bounces=4; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=1; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.fps=24; s.render.use_motion_blur=blur; s.render.motion_blur_shutter=.45; s.view_settings.view_transform='Standard'; s.render.use_persistent_data=True; s.render.image_settings.file_format='PNG'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); mats()
